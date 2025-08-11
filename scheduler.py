# scheduler.py - Automated Flight Price Monitoring
# This file runs the flight price checker every 30 minutes automatically

import schedule
import time
import logging
from datetime import datetime
from main import check_flight_prices
import yaml

# Set up logging for the scheduler
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/scheduler.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

def get_user_flight_preferences():
    """
    Ask the user for their flight search preferences through the terminal.
    
    Returns:
        dict: User's flight preferences
    """
    print("✈️ FLIGHT PRICE MONITOR SETUP")
    print("=" * 50)
    print("Let's set up your flight search preferences:")
    print()
    
    # Get flight details from user
    print("🌍 FLIGHT ROUTE:")
    print("Common airport codes:")
    print("  • ISB - Islamabad International")
    print("  • KHI - Karachi Jinnah International") 
    print("  • LHE - Lahore Allama Iqbal International")
    print("  • LHR - London Heathrow")
    print("  • DXB - Dubai International")
    print()
    
    origin = input("From which airport? (e.g., ISB): ").strip().upper()
    destination = input("To which airport? (e.g., KHI): ").strip().upper()
    
    print("\n📅 TRAVEL DATE:")
    departure_date = input("Departure date (YYYY-MM-DD, e.g., 2025-09-15): ").strip()
    
    print("\n👥 PASSENGERS:")
    adults = input("Number of adult passengers (default: 1): ").strip()
    adults = int(adults) if adults else 1
    
    print("\n💰 BUDGET:")
    print("This is your maximum price threshold in USD.")
    print("You'll get email alerts when flights are cheaper than this!")
    budget = input("Maximum budget in USD (e.g., 200): ").strip()
    budget = int(budget) if budget else 200
    
    print("\n📧 EMAIL:")
    email = input("Your email address for alerts: ").strip()
    
    # Create preferences dictionary
    preferences = {
        'flight_search': {
            'origin': origin,
            'destination': destination, 
            'departure_date': departure_date,
            'adults': adults,
            'price_threshold': budget,
            'max_results': 50
        },
        'email': {
            'recipient': email,
            'subject_prefix': "🔔 Flight Alert"
        },
        'scheduler': {
            'interval_minutes': 30,
            'max_retries': 3
        },
        'logging': {
            'level': "INFO",
            'file': "logs/flight_monitor.log"
        }
    }
    
    return preferences

def save_preferences_to_config(preferences):
    """
    Save user preferences to config.yaml file.
    
    Args:
        preferences (dict): User's flight preferences
    """
    try:
        with open('config.yaml', 'w') as file:
            yaml.dump(preferences, file, default_flow_style=False, indent=2)
        print("\n✅ Your preferences have been saved to config.yaml!")
        return True
    except Exception as error:
        print(f"\n❌ Failed to save preferences: {error}")
        return False

def display_user_preferences(preferences):
    """
    Display the user's current preferences in a nice format.
    
    Args:
        preferences (dict): User's flight preferences
    """
    flight = preferences['flight_search']
    email = preferences['email']
    
    print("\n📋 YOUR FLIGHT MONITORING SETTINGS:")
    print("=" * 50)
    print(f"Route:           {flight['origin']} → {flight['destination']}")
    print(f"Departure:       {flight['departure_date']}")
    print(f"Passengers:      {flight['adults']} adult(s)")
    print(f"Budget Limit:    ${flight['price_threshold']} USD")
    print(f"Email Alerts:    {email['recipient']}")
    print(f"Check Frequency: Every 30 minutes")
    print("=" * 50)

def run_scheduled_check():
    """
    Run a scheduled flight price check.
    This function is called automatically every 30 minutes.
    """
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"\n⏰ SCHEDULED CHECK STARTING AT {current_time}")
    print("=" * 60)
    
    try:
        # Run the main flight price checking function
        success = check_flight_prices()
        
        if success:
            print("✅ Scheduled flight check completed successfully!")
            logging.info("Scheduled flight check completed successfully")
        else:
            print("⚠️ Scheduled flight check encountered issues")
            logging.warning("Scheduled flight check failed")
            
    except Exception as error:
        print(f"❌ Error during scheduled check: {error}")
        logging.error(f"Scheduled check error: {error}")
    
    print("=" * 60)
    print("⏳ Next check will run in 30 minutes...")
    print()

def start_monitoring():
    """
    Start the automated flight price monitoring system.
    This will check for flight prices every 30 minutes.
    """
    print("🚀 STARTING AUTOMATED FLIGHT PRICE MONITOR")
    print("=" * 60)
    print("📧 You will receive email alerts when flight prices drop!")
    print("⏰ Checking every 30 minutes...")
    print("🛑 Press Ctrl+C to stop the monitor")
    print("=" * 60)

    # Schedule the flight check to run every 30 minutes
    schedule.every(30).minutes.do(run_scheduled_check)
    
    # Run the first check immediately
    print("🔍 Running initial flight price check...")
    run_scheduled_check()
    
    # Keep the scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute if it's time to run
            
    except KeyboardInterrupt:
        print("\n🛑 Flight Price Monitor stopped by user")
        print("✈️ Thank you for using the Flight Price Monitor!")
        logging.info("Scheduler stopped by user")

def run_single_check():
    """
    Run a single flight price check (for testing).
    """
    print("🧪 RUNNING SINGLE TEST CHECK")
    print("=" * 40)
    run_scheduled_check()

if __name__ == "__main__":
    print("🌟 WELCOME TO FLIGHT PRICE MONITOR!")
    print("=" * 50)
    print("This tool will help you monitor flight prices and send email alerts")
    print("when great deals are found!")
    print()
    
    # Step 1: Get user preferences
    preferences = get_user_flight_preferences()
    
    # Step 2: Save preferences to config file
    if save_preferences_to_config(preferences):
        # Step 3: Display current settings
        display_user_preferences(preferences)
        
        # Step 4: Show action menu
        print("\n🚀 WHAT WOULD YOU LIKE TO DO?")
        print("=" * 40)
        print("1. Start automated monitoring (every 30 minutes)")
        print("2. Run single test check") 
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            print("\n🎯 Starting automated flight monitoring...")
            start_monitoring()
        elif choice == "2":
            print("\n🧪 Running single test check...")
            run_single_check()
        elif choice == "3":
            print("\n👋 Thank you for using Flight Price Monitor!")
        else:
            print("\n❌ Invalid choice. Please run the script again.")
    else:
        print("\n❌ Cannot start monitoring without saving preferences.")
        print("Please check the error and try again.")
