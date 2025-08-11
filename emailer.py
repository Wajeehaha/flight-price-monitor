# flight_price_checker/emailer.py

import smtplib
import os
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from dotenv import load_dotenv

class FlightEmailer:
    """
    A simple email system for sending flight price alerts.
    
    This class helps you send email notifications when flight prices
    drop below your budget threshold.
    """
    
    def __init__(self):
        """Set up the email system with your Gmail credentials."""
        load_dotenv()
        
        # Gmail settings for sending emails
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        
        # Get your email credentials from the .env file
        self.email_address = os.getenv('EMAIL_ADDRESS')
        self.email_password = os.getenv('EMAIL_PASSWORD')
        
        # Make sure credentials are provided
        if not self.email_address or not self.email_password:
            raise ValueError("Please set EMAIL_ADDRESS and EMAIL_PASSWORD in your .env file")
    
    def send_price_alert(self, flight_info, recipient_email, budget_threshold):
        """
        Send an email alert when a great flight deal is found.
        
        Args:
            flight_info (dict): Details about the cheap flight found
            recipient_email (str): Where to send the alert
            budget_threshold (float): The budget limit that was met
            
        Returns:
            bool: True if email was sent successfully, False if it failed
        """
        try:
            print(f"📧 Preparing email alert for {recipient_email}...")
            
            # Create the email subject and message
            email_subject = self._create_email_subject(flight_info)
            email_message = self._create_email_message(flight_info, budget_threshold)
            
            # Set up the email
            message = MIMEMultipart()
            message["From"] = self.email_address
            message["To"] = recipient_email
            message["Subject"] = email_subject
            
            # Add the message content
            message.attach(MIMEText(email_message, "plain"))
            
            # Send the email through Gmail
            print("📤 Sending email...")
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Enable secure connection
                server.login(self.email_address, self.email_password)
                
                email_text = message.as_string()
                server.sendmail(self.email_address, recipient_email, email_text)
            
            print(f"✅ Flight alert email sent successfully!")
            logging.info(f"Price alert email sent to {recipient_email}")
            return True
            
        except Exception as error:
            print(f"❌ Failed to send email: {error}")
            logging.error(f"Email sending failed: {error}")
            return False
    
    def _create_email_subject(self, flight_info):
        """
        Create a catchy email subject line for the flight deal.
        
        Args:
            flight_info (dict): Flight details including price and route info
            
        Returns:
            str: Email subject line that grabs attention
        """
        price_pkr = flight_info['price']
        original_price = flight_info.get('original_price', price_pkr)
        original_currency = flight_info.get('original_currency', 'PKR')
        
        return f"🎉 Amazing Flight Deal Alert! Only {original_price} {original_currency} (₨{price_pkr:,.0f})"
    
    def _create_email_message(self, flight_info, budget_threshold):
        """
        Create a detailed, friendly email message about the flight deal.
        
        Args:
            flight_info (dict): All the flight details (price, airline, times, etc.)
            budget_threshold (float): The budget limit that was met
            
        Returns:
            str: Complete email message ready to send
        """
        # Get the basic flight information
        price_pkr = flight_info['price']
        original_price = flight_info.get('original_price', price_pkr)
        original_currency = flight_info.get('original_currency', 'PKR')
        airline = flight_info['airline']
        departure_time = flight_info['departure_time']
        
        # Make the departure time look nice and readable
        try:
            dt = datetime.fromisoformat(departure_time.replace('Z', '+00:00'))
            readable_time = dt.strftime("%I:%M %p on %B %d, %Y")
        except:
            readable_time = departure_time
        
        # Figure out the route from the flight data
        try:
            segments = flight_info['full_flight_data']['itineraries'][0]['segments'][0]
            from_airport = segments['departure']['iataCode']
            to_airport = segments['arrival']['iataCode']
            flight_route = f"{from_airport} → {to_airport}"
        except:
            flight_route = "Flight Route"
        
        # Create the friendly email message
        email_text = f"""🎉 FANTASTIC NEWS! We found you an amazing flight deal!

✈️  FLIGHT DETAILS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Route:           {flight_route}
Airline:         {airline}
Departure:       {readable_time}
Price:           {original_price} {original_currency} (≈ ₨{price_pkr:,.0f})
Your Budget:     ${budget_threshold} USD

🎯 GREAT DEAL ALERT:
This flight is within your budget! This is exactly what you've been waiting for.

⚠️  DON'T WAIT TOO LONG:
• Flight prices change every few minutes - book quickly!
• Double-check times and dates on the airline website
• Make sure you have the right airport locations

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This alert was automatically sent by your Flight Price Monitor.
Alert sent on: {datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}

Safe travels and enjoy your trip! ✈️🌍
"""
        
        return email_text
    
    def test_email_connection(self, recipient_email):
        """
        Send a test email to make sure everything is working properly.
        
        Args:
            recipient_email (str): Email address to send the test to
            
        Returns:
            bool: True if the test email was sent successfully, False if there were problems
        """
        try:
            print("🧪 Sending test email to check if everything is working...")
            
            # Create a simple test message
            message = MIMEMultipart()
            message["From"] = self.email_address
            message["To"] = recipient_email
            message["Subject"] = "✅ Test Email - Your Flight Monitor is Ready!"
            
            test_message = f"""🎉 SUCCESS! Your Flight Price Monitor email system is working perfectly!

📧 Configuration Details:
• Email Server: {self.smtp_server}:{self.smtp_port}
• Sending From: {self.email_address}
• Sending To: {recipient_email}
• Test Time: {datetime.now().strftime("%Y-%m-%d at %H:%M:%S")}

🚀 What This Means:
You will now receive instant email alerts whenever we find flight prices that match your budget!

Your Flight Price Monitor is ready to help you find amazing deals! ✈️
"""
            
            message.attach(MIMEText(test_message, "plain"))
            
            # Send the test email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Secure connection
                server.login(self.email_address, self.email_password)
                
                email_text = message.as_string()
                server.sendmail(self.email_address, recipient_email, email_text)
            
            print(f"✅ Test email sent successfully to {recipient_email}!")
            logging.info(f"Test email sent successfully to {recipient_email}")
            return True
            
        except Exception as error:
            print(f"❌ Test email failed: {error}")
            logging.error(f"Test email failed: {error}")
            return False
