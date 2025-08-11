# ✈️ Flight Price Monitor

An automated flight price monitoring system that searches for flight deals and sends email alerts when prices drop below your budget threshold.

## 🌟 Features

- **Real-time Flight Search**: Uses Amadeus API to search for flights
- **Automatic Currency Conversion**: Converts prices to PKR with live exchange rates
- **Email Alerts**: Sends instant notifications when deals are found
- **Automated Monitoring**: Checks prices every 30 minutes
- **Interactive Setup**: Easy terminal-based configuration
- **Logging System**: Comprehensive logging for monitoring and debugging

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Gmail account with 2FA enabled
- Amadeus API credentials (free tier available)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/flight-price-monitor.git
   cd flight-price-monitor
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file:
   ```env
   AMADEUS_CLIENT_ID=your_amadeus_client_id
   AMADEUS_CLIENT_SECRET=your_amadeus_client_secret
   EMAIL_ADDRESS=your_gmail@gmail.com
   EMAIL_PASSWORD=your_gmail_app_password
   ```

### Configuration

Run the interactive setup:
```bash
python scheduler.py
```

This will guide you through setting up:
- Flight route (origin/destination airports)
- Travel dates
- Budget threshold
- Email preferences

## 📖 Usage

### Method 1: Interactive Scheduler (Recommended)
```bash
python scheduler.py
```
Choose from:
1. **Automated monitoring** (every 30 minutes)
2. **Single test check**
3. **Exit**

### Method 2: Single Flight Check
```bash
python main.py
```

### Method 3: Test Components
```bash
# Test API connection
python test_amadeus.py

# Test email system
python test_email.py
```

## 🏗️ Project Structure

```
flight_price_checker/
├── main.py              # Main orchestration logic
├── scraper.py           # Flight search and price analysis
├── emailer.py           # Email notification system
├── scheduler.py         # Automated monitoring with interactive setup
├── config.yaml          # Configuration file (auto-generated)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (create this)
├── logs/                # Application logs and flight data
│   ├── flight_monitor.log
│   └── flights_*.json
└── tests/               # Test files
    ├── test_amadeus.py
    └── test_email.py
```

## ⚙️ Configuration

### Flight Search Settings (`config.yaml`)
```yaml
flight_search:
  origin: "LHE"              # Departure airport code
  destination: "KHI"         # Arrival airport code
  departure_date: "2025-09-15"
  adults: 1
  price_threshold: 150       # Budget in USD
  max_results: 50

email:
  recipient: "your@email.com"
  subject_prefix: "🔔 Flight Alert"

scheduler:
  interval_minutes: 30
  max_retries: 3
```

### Environment Variables (`.env`)
```env
# Amadeus API Credentials (Get from: https://developers.amadeus.com/)
AMADEUS_CLIENT_ID=your_client_id_here
AMADEUS_CLIENT_SECRET=your_client_secret_here

# Gmail Credentials (Use App Password with 2FA)
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
```

## 🔧 API Setup

### 1. Amadeus API
1. Visit [Amadeus Developers](https://developers.amadeus.com/)
2. Create free account
3. Get your Client ID and Secret
4. Add to `.env` file

### 2. Gmail Setup
1. Enable 2-Factor Authentication on Gmail
2. Generate App Password:
   - Google Account → Security → 2-Step Verification → App Passwords
   - Select "Mail" and generate 16-character password
3. Add to `.env` file

## 📊 How It Works

1. **Flight Search**: Uses Amadeus API to search for flights
2. **Price Analysis**: Finds cheapest option and converts to PKR
3. **Budget Check**: Compares against your threshold
4. **Email Alert**: Sends notification if deal found
5. **Logging**: Records all activity for monitoring

## 🎯 Supported Airports

Common airport codes:
- **LHE** - Lahore (Allama Iqbal International)
- **ISB** - Islamabad International
- **KHI** - Karachi (Jinnah International)
- **LHR** - London Heathrow
- **DXB** - Dubai International
- **JFK** - New York JFK
- **LAX** - Los Angeles

## 📧 Email Alerts

When a flight price drops below your threshold, you'll receive:

```
🎉 Amazing Flight Deal Alert! Only 137.38 EUR (₨45,508)

✈️ FLIGHT DETAILS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Route:           LHE → KHI
Airline:         PK
Departure:       02:30 PM on September 15, 2025
Price:           137.38 EUR (≈ ₨45,508)
Your Budget:     $150 USD

🎯 GREAT DEAL ALERT:
This flight is within your budget! This is exactly what you've been waiting for.
```

## 🔍 Monitoring & Logs

- **Live monitoring**: Real-time console output
- **File logging**: Stored in `logs/flight_monitor.log`
- **Flight data**: JSON files with complete API responses
- **Email tracking**: Confirmation of sent alerts

## 🐛 Troubleshooting

### Common Issues

1. **No flights found**
   - Check airport codes are valid
   - Try different date ranges
   - Verify route exists

2. **Email not sending**
   - Confirm Gmail App Password setup
   - Check 2FA is enabled
   - Verify `.env` file format

3. **API errors**
   - Check Amadeus credentials
   - Verify internet connection
   - Check API rate limits

### Debug Commands
```bash
# Test API connection
python test_amadeus.py

# Test email system
python test_email.py

# Check logs
tail -f logs/flight_monitor.log
```

## 📈 Example Output

```bash
🌟 Welcome to your personal Flight Price Monitor!
💡 This program will search for flights and email you when prices drop!
============================================================

🚀 Starting our flight price hunt at 2025-08-08 15:33:00
📄 Loading our flight search settings...
✅ Settings loaded successfully!
🔧 Setting up our flight searcher and email system...
✅ All tools are ready to go!
🎯 Looking for flights: LHE → KHI on 2025-09-15
💰 Our budget limit: $150 USD
👥 Number of travelers: 1
🔍 Searching for available flights...
✅ Found 4 flights!
💰 Finding the best deal among all flights...
🎯 Checking if this deal fits our budget...
🚨 AMAZING! We found a flight within your budget!
📧 Sending you an email alert right now...
✅ Great news! Your email alert has been sent successfully!

🎉 Flight price check completed successfully!
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Amadeus API](https://developers.amadeus.com/) for flight data
- [Exchange Rates API](https://exchangerate.host/) for currency conversion
- Gmail SMTP for email notifications

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the troubleshooting section
- Review logs in `logs/flight_monitor.log`

---

Made with ❤️ for travelers looking for the best flight deals!
