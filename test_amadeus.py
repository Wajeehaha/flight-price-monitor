# test_amadeus.py

from scraper import FlightScraper
import json

def test_amadeus_connection():
    """Test basic Amadeus API connection"""
    scraper = FlightScraper()
    
    # Test flight search
    print("🔍 Testing Amadeus API connection...")
    
    results = scraper.search_flights(
        origin="KHI",
        destination="ISB", 
        departure_date="2025-09-15",
        number_of_adults=1
    )
    
    if results:
        print(f"✅ API connection successful! Found {len(results)} flights")
        
        # Test price extraction
        lowest_flight = scraper.find_cheapest_flight(results)
        if lowest_flight:
            print(f"💰 Lowest price: {lowest_flight['price']:.2f} PKR")
            print(f"✈️ Airline: {lowest_flight['airline']}")
            print(f"🕐 Departure: {lowest_flight['departure_time']}")
            print(f"💱 Original: {lowest_flight['original_price']} {lowest_flight['original_currency']}")
        else:
            print("❌ Could not extract price data")
    else:
        print("❌ API connection failed - check your credentials")

if __name__ == "__main__":
    test_amadeus_connection()