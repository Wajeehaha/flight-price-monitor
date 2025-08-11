# flight_price_checker/scraper.py

import os
import json
import logging
import requests
from datetime import datetime
from amadeus import Client, ResponseError
from dotenv import load_dotenv

class FlightScraper:
    """
    A simple flight price scraper using the Amadeus API.
    
    This class helps you search for flights, find the cheapest options,
    and check if prices meet your budget requirements.
    """
    
    def __init__(self):
        """Initialize the flight scraper with Amadeus API credentials."""
        load_dotenv()
        
        # Set up the Amadeus API client using credentials from environment variables
        self.client = Client(
            client_id=os.getenv('AMADEUS_API_KEY'),
            client_secret=os.getenv('AMADEUS_API_SECRET')
        )
        
        # Default currency conversion rates (backup in case API fails)
        self.backup_exchange_rates = {
            'EUR': {'PKR': 305, 'USD': 1.08},
            'USD': {'PKR': 285, 'EUR': 0.92},
            'GBP': {'PKR': 355, 'USD': 1.25}
        }
    def search_flights(self, origin, destination, departure_date, number_of_adults=1):
        """
        Search for available flights between two cities.
        
        Args:
            origin (str): Departure airport code (like 'LHE' for Lahore)
            destination (str): Arrival airport code (like 'KHI' for Karachi)
            departure_date (str): When you want to fly (format: 'YYYY-MM-DD')
            number_of_adults (int): How many adult passengers (default: 1)
            
        Returns:
            list: Flight options found, or None if something went wrong
        """
        try:
            # Make the API call to Amadeus
            response = self.client.shopping.flight_offers_search.get(
                originLocationCode=origin,
                destinationLocationCode=destination,
                departureDate=departure_date,
                adults=number_of_adults,
                max=50  # Get up to 50 flight options
            )
            
            # Save the raw response for later inspection
            self._save_flight_data_to_file(response.data, origin, destination, departure_date)
            
            logging.info(f"Found {len(response.data)} flights from {origin} to {destination}")
            return response.data
            
        except ResponseError as error:
            logging.error(f"Amadeus API Error: {error}")
            return None
            
        except Exception as unexpected_error:
            logging.error(f"Unexpected error: {unexpected_error}")
            return None
    
    def find_cheapest_flight(self, flight_results):
        """
        Find the cheapest flight from a list of flight options.
        
        Args:
            flight_results (list): List of flight data from the API
            
        Returns:
            dict: Information about the cheapest flight, or None if no flights found
        """
        if not flight_results:
            logging.warning("No flight data to analyze")
            return None
            
        cheapest_flights = []
        all_prices = []
        
        for flight in flight_results:
            try:
                # Get the original price and currency
                original_price = float(flight['price']['total'])
                original_currency = flight['price']['currency']
                
                # Convert price to PKR immediately
                price_pkr = self.convert_price_to_pkr(original_price, original_currency)
                
                # Get basic flight information
                first_segment = flight['itineraries'][0]['segments'][0]
                airline_code = first_segment['carrierCode']
                departure_time = first_segment['departure']['at']
                
                # Store flight details with PKR price
                flight_info = {
                    'price': price_pkr,  # Now in PKR
                    'original_price': original_price,  # Keep original for reference
                    'original_currency': original_currency,  # Keep original currency
                    'currency': 'PKR',  # All prices now in PKR
                    'airline': airline_code,
                    'departure_time': departure_time,
                    'full_flight_data': flight
                }
                
                cheapest_flights.append(flight_info)
                all_prices.append(price_pkr)  # Store PKR prices
                
            except KeyError as missing_field:
                logging.warning(f"Missing flight data field: {missing_field}")
                continue
        
        if all_prices:
            lowest_price = min(all_prices)
            logging.info(f"Cheapest flight found: {lowest_price:.2f} PKR")
            
            # Find the flight with the lowest price
            cheapest_flight = next(
                flight for flight in cheapest_flights 
                if flight['price'] == lowest_price
            )
            return cheapest_flight
        
        logging.warning("No valid flights found")
        return None
    
    def _save_flight_data_to_file(self, flight_data, origin, destination, departure_date):
        """
        Save flight search results to a JSON file for later review.
        
        This is helpful for debugging and analyzing the API responses.
        """
        try:
            # Create a descriptive filename
            filename = f"flights_{origin}_to_{destination}_{departure_date}.json"
            logs_folder = "logs"
            file_path = os.path.join(logs_folder, filename)
            
            # Make sure the logs folder exists
            os.makedirs(logs_folder, exist_ok=True)
            
            # Save the data in a readable format
            with open(file_path, 'w', encoding='utf-8') as file:
                json.dump(flight_data, file, indent=2, ensure_ascii=False)
            
            logging.info(f"Flight data saved to: {file_path}")
            
        except Exception as error:
            logging.error(f"Failed to save JSON response: {error}")
    
    def show_flight_summary(self, flight_data):
        """
        Display a helpful summary of the flight search results.
        
        This gives you a quick overview of what flights were found
        and their price range.
        """
        if not flight_data:
            print("❌ No flight data to summarize")
            return
            
        total_flights = len(flight_data)
        print(f"\n📊 FLIGHT SEARCH SUMMARY")
        print(f"{'='*40}")
        print(f"Total flights found: {total_flights}")
        
        if total_flights > 0:
            # Show details about the first flight as an example
            sample_flight = flight_data[0]
            sample_price = sample_flight.get('price', {}).get('total', 'Unknown')
            sample_currency = sample_flight.get('price', {}).get('currency', 'Unknown')
            
            print(f"\nSample flight details:")
            print(f"  💰 Price: {sample_price} {sample_currency}")
            print(f"  ✈️  Itineraries: {len(sample_flight.get('itineraries', []))}")
            
            if sample_flight.get('itineraries'):
                segments = sample_flight['itineraries'][0].get('segments', [])
                print(f"  🛫 Flight segments: {len(segments)}")
            
            # Show what information is available
            print(f"\n🔑 Available flight information:")
            for key in sample_flight.keys():
                print(f"     • {key}")
        
        # Calculate and show price statistics
        self._show_price_statistics(flight_data)
    
    def _show_price_statistics(self, flight_data):
        """Calculate and display price statistics for the flights."""
        prices = []
        
        for flight in flight_data:
            try:
                # Try to get converted PKR price first, fallback to original
                if 'price' in flight and isinstance(flight['price'], dict):
                    # Original API data structure
                    price = float(flight['price']['total'])
                    currency = flight['price']['currency']
                    # Convert to PKR for statistics
                    price_pkr = self.convert_price_to_pkr(price, currency)
                    prices.append(price_pkr)
                else:
                    # Already processed flight data (from find_cheapest_flight)
                    price = float(flight['price'])
                    prices.append(price)
            except (KeyError, ValueError, TypeError):
                continue  # Skip flights with invalid price data
        
        if prices:
            print(f"\n💰 Price Analysis (PKR):")
            print(f"     Cheapest:  {min(prices):.2f}")
            print(f"     Most expensive: {max(prices):.2f}")
            print(f"     Average:   {sum(prices)/len(prices):.2f}")
            print(f"     Total options with valid prices: {len(prices)}")
        else:
            print(f"\n⚠️  No valid price data found")
    
    def get_current_exchange_rate(self, from_currency, to_currency="PKR"):
        """
        Get the current exchange rate between two currencies.
        
        Args:
            from_currency (str): Currency to convert from (like 'USD', 'EUR')
            to_currency (str): Currency to convert to (default: 'PKR')
            
        Returns:
            float: Exchange rate, or a backup rate if the API fails
        """
        try:
            # Use a free exchange rate API
            api_url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
            response = requests.get(api_url, timeout=10)
            
            if response.status_code == 200:
                exchange_data = response.json()
                
                if to_currency in exchange_data['rates']:
                    rate = exchange_data['rates'][to_currency]
                    return rate
            
            # If the API fails, use our backup rates
            return self._get_backup_exchange_rate(from_currency, to_currency)
                
        except Exception as error:
            logging.error(f"Exchange rate API error: {error}")
            return self._get_backup_exchange_rate(from_currency, to_currency)
    
    def _get_backup_exchange_rate(self, from_currency, to_currency):
        """Get backup exchange rate when the API is unavailable."""
        if from_currency in self.backup_exchange_rates:
            if to_currency in self.backup_exchange_rates[from_currency]:
                rate = self.backup_exchange_rates[from_currency][to_currency]
                return rate
        
        # Last resort - no conversion
        return 1
    
    def convert_price_to_pkr(self, price, original_currency):
        """
        Convert a flight price to Pakistani Rupees.
        
        Args:
            price (float): The original price
            original_currency (str): The currency of the original price
            
        Returns:
            float: Price converted to PKR
        """
        if original_currency.upper() == 'PKR':
            return price
            
        exchange_rate = self.get_current_exchange_rate(original_currency, 'PKR')
        converted_price = price * exchange_rate
        
        return converted_price
    
    def is_price_below_budget(self, flight_info, budget_limit_usd):
        """
        Check if a flight price is within your budget.
        
        Args:
            flight_info (dict): Flight information with price already converted to PKR
            budget_limit_usd (float): Your budget limit in US Dollars
            
        Returns:
            bool: True if the flight is affordable, False if it's too expensive
        """
        if not flight_info:
            print("❌ No flight information provided")
            return False
            
        # Flight price is already in PKR from find_cheapest_flight
        flight_price_pkr = flight_info['price']
        original_price = flight_info.get('original_price', flight_price_pkr)
        original_currency = flight_info.get('original_currency', 'PKR')
        
        # Convert your budget limit to PKR for comparison
        budget_pkr = self.convert_price_to_pkr(budget_limit_usd, 'USD')
        
        is_affordable = flight_price_pkr <= budget_pkr
        savings_or_excess = abs(flight_price_pkr - budget_pkr)
        
        if is_affordable:
            logging.info(f"Flight within budget: {flight_price_pkr:.2f} PKR vs {budget_pkr:.2f} PKR budget")
        else:
            logging.info(f"Flight over budget: {flight_price_pkr:.2f} PKR vs {budget_pkr:.2f} PKR budget (over by {savings_or_excess:.2f} PKR)")
            
        return is_affordable