# # test_json_response.py

# from scraper import FlightScraper
# import json
# import os

# def inspect_amadeus_response():
#     """Detailed inspection of Amadeus API response"""
#     print("🔍 Inspecting Amadeus API Response Structure...")
    
#     scraper = FlightScraper()
    
#     # Test flight search
#     results = scraper.search_flights(
#         origin="LHR",
#         destination="KHI", 
#         departure_date="2025-09-15",
#         adults=1
#     )
    
#     if results:
#         print(f"✅ Found {len(results)} flights")
        
#         # Print response summary
#         scraper.show_flight_summary(results)
        
#         # Show detailed structure of first flight
#         print(f"\n🔬 Detailed structure of first flight:")
#         print("=" * 50)
#         print(json.dumps(results[0], indent=2))
#         print("=" * 50)
        
#         # Show all airline codes found
#         airlines = set()
#         for flight in results:
#             try:
#                 segments = flight['itineraries'][0]['segments']
#                 for segment in segments:
#                     airlines.add(segment['carrierCode'])
#             except:
#                 continue
        
#         print(f"\n✈️ Airlines found: {', '.join(sorted(airlines))}")
        
#         # Show departure times
#         print(f"\n🕐 Sample departure times:")
#         for i, flight in enumerate(results[:5]):  # First 5 flights
#             try:
#                 departure = flight['itineraries'][0]['segments'][0]['departure']['at']
#                 price = flight['price']['total']
#                 airline = flight['itineraries'][0]['segments'][0]['carrierCode']
#                 print(f"   {i+1}. {airline} - {departure} - ${price}")
#             except:
#                 continue
        
#         # Check what JSON file was created
#         json_files = [f for f in os.listdir('logs') if f.endswith('.json')]
#         if json_files:
#             latest_file = max(json_files, key=lambda x: os.path.getctime(os.path.join('logs', x)))
#             print(f"\n📁 JSON response saved to: logs/{latest_file}")
#             print(f"   You can open this file to see the complete raw response!")
    
#     else:
#         print("❌ No flight data received")

# def show_specific_fields():
#     """Show specific fields from the API response"""
#     print("\n" + "=" * 60)
#     print("🎯 EXTRACTING SPECIFIC FIELDS")
#     print("=" * 60)
    
#     scraper = FlightScraper()
#     results = scraper.search_flights("JFK", "LAX", "2025-09-15")
    
#     if results and len(results) > 0:
#         flight = results[0]  # First flight
        
#         print("📋 Available data fields:")
#         print(f"🏷️  Flight ID: {flight.get('id', 'N/A')}")
#         print(f"💰 Total Price: ${flight.get('price', {}).get('total', 'N/A')}")
#         print(f"💵 Base Price: ${flight.get('price', {}).get('base', 'N/A')}")
#         print(f"🌍 Currency: {flight.get('price', {}).get('currency', 'N/A')}")
#         print(f"🎫 Bookable Seats: {flight.get('numberOfBookableSeats', 'N/A')}")
        
#         # Itinerary details
#         if 'itineraries' in flight and len(flight['itineraries']) > 0:
#             itinerary = flight['itineraries'][0]
#             print(f"⏱️  Total Duration: {itinerary.get('duration', 'N/A')}")
            
#             # Segment details
#             if 'segments' in itinerary and len(itinerary['segments']) > 0:
#                 segment = itinerary['segments'][0]
                
#                 print(f"🛫 Departure Airport: {segment.get('departure', {}).get('iataCode', 'N/A')}")
#                 print(f"🕐 Departure Time: {segment.get('departure', {}).get('at', 'N/A')}")
#                 print(f"🛬 Arrival Airport: {segment.get('arrival', {}).get('iataCode', 'N/A')}")
#                 print(f"🕑 Arrival Time: {segment.get('arrival', {}).get('at', 'N/A')}")
#                 print(f"✈️  Airline Code: {segment.get('carrierCode', 'N/A')}")
#                 print(f"🔢 Flight Number: {segment.get('number', 'N/A')}")
#                 print(f"🛩️  Aircraft: {segment.get('aircraft', {}).get('code', 'N/A')}")

# if __name__ == "__main__":
#     inspect_amadeus_response()
#     show_specific_fields()
