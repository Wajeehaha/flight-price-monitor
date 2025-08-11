# Flight Price Monitor - Project Structure

## 🚀 MAIN APPLICATION FILES (Required)

### Core Application
- `main.py` - **MAIN ENTRY POINT** - Run this to start the flight monitor
- `scraper.py` - Flight search and price analysis engine  
- `emailer.py` - Email notification system
- `scheduler.py` - Automated scheduling (needs implementation)

### Configuration
- `config.yaml` - Flight search settings and email configuration
- `.env` - Email credentials (Gmail app password)
- `requirements.txt` - Python dependencies

### Package Structure
- `__init__.py` - Python package initialization

## 🧪 TESTING FILES (Optional)

### Working Test Files (Keep for debugging)
- `test_amadeus.py` - Test Amadeus API connection
- `test_email.py` - Test email system functionality

### Outdated Test Files (Can be removed)
- `test_config_route.py` - Empty file
- `test_currency_conversion.py` - All code commented out
- `test_json_response.py` - Uses outdated function names
- `debug_airport_codes.py` - All code commented out

### Empty Files (Can be removed)
- `db.py` - Empty, no database functionality
- `utilis.py` - Empty, no utility functions
- `logs/tests/` - Directory with empty test files

## 📁 GENERATED FILES (Keep)

### Logs and Data
- `logs/flight_monitor.log` - Application log file
- `logs/flights_*.json` - Saved flight search results
- `__pycache__/` - Python compiled files (auto-generated)

## 🎯 HOW TO USE

### Run the Flight Monitor:
```bash
python main.py
```

### Test Components:
```bash
python test_amadeus.py  # Test API connection
python test_email.py    # Test email system
```

### Automated Monitoring (Future):
```bash
python scheduler.py     # Run automated 30-minute checks
```

## 📝 DEVELOPMENT STATUS

✅ **COMPLETED:**
- Flight search with Amadeus API
- Automatic PKR currency conversion  
- Email alerts with Gmail SMTP
- Main orchestration logic
- Configuration management

🔄 **IN PROGRESS:**
- Automated scheduling system

⭐ **MAIN ENTRY POINT:** `main.py` is the primary file to run the application.
