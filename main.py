# main.py - Your Flight Price Monitor Control Center
# This is the main file that brings everything together!

# Import the tools we created to search flights and send emails
from scraper import FlightScraper
from emailer import FlightEmailer
import yaml
import logging
from datetime import datetime

# Set up a logging system to keep track of what happens
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/flight_monitor.log', encoding='utf-8'),  # Save to file with UTF-8 encoding
       # logging.StreamHandler()  # Also show on screen
    ]
)

def load_settings():
    """
    Load all the settings from our config.yaml file.
    This tells us which flights to search for and where to send emails.
    
    Returns:
        dict: All the settings we need, or None if something went wrong
    """
    try:
        with open('config.yaml', 'r') as file:
            settings = yaml.safe_load(file)
        print("✅ Settings loaded successfully!")
        return settings
    except Exception as error:
        print(f"❌ Oops! Couldn't load settings: {error}")
        logging.error(f"Failed to load config: {error}")
        return None

def check_flight_prices():
    """
    This is the main function that does all the work!
    It searches for flights, checks prices, and sends emails when we find good deals.
    
    Here's what it does step by step:
    1. Load our settings (which flights to search, budget, email address)
    2. Set up our flight searcher and email sender
    3. Search for flights using the Amadeus API
    4. Find the cheapest flight available
    5. Check if it's within our budget
    6. Send an email alert if we found a great deal!
    """
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"\n🚀 Starting our flight price hunt at {current_time}")
    
    # STEP 1: Load our settings from the config file
    print("📄 Loading our flight search settings...")
    settings = load_settings()
    if not settings:
        print("❌ Can't search for flights without proper settings!")
        return False
    
    # STEP 2: Create our flight searcher and email sender tools
    print("🔧 Setting up our flight searcher and email system...")
    try:
        flight_searcher = FlightScraper()
        email_sender = FlightEmailer()
        print("✅ All tools are ready to go!")
    except Exception as error:
        print(f"❌ Something went wrong setting up our tools: {error}")
        logging.error(f"Failed to initialize components: {error}")
        return False
    
    # STEP 3: Get all the details from our settings
    flight_details = settings['flight_search']
    email_details = settings['email']
    
    from_airport = flight_details['origin']
    to_airport = flight_details['destination']
    travel_date = flight_details['departure_date']
    number_of_people = flight_details['adults']
    budget_limit = flight_details['price_threshold']
    send_emails_to = email_details['recipient']
    
    print(f"🎯 Looking for flights: {from_airport} → {to_airport} on {travel_date}")
    print(f"💰 Our budget limit: ${budget_limit} USD")
    print(f"👥 Number of travelers: {number_of_people}")
    
    # STEP 4: Search for available flights
    print("🔍 Searching for available flights...")
    available_flights = flight_searcher.search_flights(from_airport, to_airport, travel_date, number_of_people)
    
    if not available_flights:
        print("❌ Sorry, no flights found for your search!")
        logging.warning("No flights found")
        return False
    
    print(f"✅ Found {len(available_flights)} flights!")
    
    # STEP 5: Find the cheapest flight from all available options
    print("💰 Finding the best deal among all flights...")
    best_deal = flight_searcher.find_cheapest_flight(available_flights)
    
    if not best_deal:
        print("❌ Couldn't figure out which flight is cheapest")
        logging.warning("Could not determine cheapest flight")
        return False
    
    # STEP 6: Check if the price is within our budget
    print("🎯 Checking if this deal fits our budget...")
    is_affordable = flight_searcher.is_price_below_budget(best_deal, budget_limit)
    
    # STEP 7: Send email alert if we found a great deal!
    if is_affordable:
        print("🚨 AMAZING! We found a flight within your budget!")
        print("� Sending you an email alert right now...")
        
        email_success = email_sender.send_price_alert(best_deal, send_emails_to, budget_limit)
        
        if email_success:
            print("✅ Great news! Your email alert has been sent successfully!")
            flight_price = best_deal['price']
            logging.info(f"Price alert sent for {from_airport}-{to_airport}: PKR {flight_price:,.2f}")
            return True
        else:
            print("❌ Found a great deal but couldn't send the email alert")
            logging.error("Failed to send price alert email")
            return False
    else:
        flight_price = best_deal['price']
        print(f"📊 Flight found for PKR {flight_price:,.2f} but it's above your ${budget_limit} budget")
        print("🔄 Don't worry! We'll keep checking for better deals")
        logging.info(f"Price check completed: PKR {flight_price:,.2f} (above ${budget_limit} threshold)")
        return True

# Run our flight price checker!
if __name__ == "__main__":
    print("🌟 Welcome to your personal Flight Price Monitor!")
    print("💡 This program will search for flights and email you when prices drop!")
    print("=" * 60)
    
    # Start the flight price checking process
    success = check_flight_prices()
    
    if success:
        print("\n🎉 Flight price check completed successfully!")
        print("🔄 This program can run automatically every 30 minutes to keep watching prices")
    else:
        print("\n⚠️  Something went wrong during the flight check")
        print("💡 Check the error messages above and make sure your settings are correct")
    
    print("=" * 60)
    print("✈️ Happy travels! Your Flight Price Monitor is working for you!")
