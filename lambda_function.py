from datetime import datetime

def lambda_handler(event, context):
    try:
        # Extract slot values from Lex V2 format
        slots = event['interpretations'][0]['intent']['slots']
        
        # Get slot values with safety checks
        location = slots['Location']['value']['interpretedValue']
        check_in = slots['CheckInDate']['value']['interpretedValue']
        check_out = slots['CheckOutDate']['value']['interpretedValue']
        room_type = slots['RoomType']['value']['interpretedValue']
        guests = slots['Guests']['value']['interpretedValue']
        
        # Calculate number of nights 
        date_format = "%Y-%m-%d"
        nights = (datetime.strptime(check_out, date_format) - datetime.strptime(check_in, date_format)).days
        
        # Validate nights is positive
        if nights <= 0:
            raise ValueError("Check-out date must be after check-in date.")
        
        # Define room prices
        room_prices = {
            "Classic": 500,
            "Deluxe": 1000,
            "Suite": 1500,
            "Duplex": 2000
        }
        
        # Calculate total price
        price_per_night = room_prices.get(room_type, 0)
        total_price = price_per_night * nights
        
        # Prepare confirmation message
        confirmation_msg = (
            f"✅ Booking Confirmed!\n"
            f"📍 **Location:** {location}\n"
            f"🏨 **Room Type:** {room_type}\n"
            f"📅 **Stay Duration:** {nights} nights ({check_in} to {check_out})\n"
            f"👥 **Guests:** {guests}\n"
            f"💵 **Total Price:** ${total_price}\n\n"
            f"Type 'YES' to confirm or 'NO' to cancel."
        )
        
        # Return V2 response format
        return {
            "sessionState": {
                "dialogAction": {
                    "type": "Close"
                },
                "intent": {
                    "name": event['sessionState']['intent']['name'],
                    "state": "Fulfilled",
                    "slots": slots
                }
            },
            "messages": [{
                "contentType": "PlainText",
                "content": confirmation_msg
            }]
        }
        
    except KeyError as e:
        error_msg = f"Missing required field: {str(e)}"
        return error_response(event, error_msg)
    except ValueError as e:
        error_msg = f"Invalid date range: {str(e)}"
        return error_response(event, error_msg)
    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        return error_response(event, error_msg)

def error_response(event, error_message):
    """Helper function for error responses"""
    return {
        "sessionState": {
            "dialogAction": {
                "type": "Close"
            },
            "intent": {
                "name": event['sessionState']['intent']['name'],
                "state": "Failed"
            }
        },
        "messages": [{
            "contentType": "PlainText",
            "content": error_message
        }]
    }