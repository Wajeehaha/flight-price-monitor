# test_email.py
from emailer import FlightEmailer

def test_email():
    try:
        # Initialize emailer
        emailer = FlightEmailer()
        
        # Debug: Check if credentials are loaded
        print(f"📧 Email address: {emailer.email_address}")
        print(f"🔑 Password loaded: {'Yes' if emailer.email_password else 'No'}")
        print(f"🔑 Password length: {len(emailer.email_password) if emailer.email_password else 0}")
        
        # Test email connection
        recipient = "wajeehazulfiqar120@gmail.com"  # Use the email from your config
        success = emailer.test_email_connection(recipient)
        
        if success:
            print("✅ Email system is working!")
        else:
            print("❌ Email system failed!")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_email()