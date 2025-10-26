# 🏨 Hotel Booking Chatbot

A cloud-native conversational AI chatbot built with **Amazon Lex** and **AWS Lambda** that automates hotel reservations with real-time price calculation and validation.

![AWS](https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws)
![Python](https://img.shields.io/badge/Python-3.9-blue?logo=python)
![Lex](https://img.shields.io/badge/Amazon-Lex-blue?logo=amazon)
![Lambda](https://img.shields.io/badge/AWS-Lambda-orange)

## 🌟 Features

- **Natural Language Processing**: Understands user booking requests through conversational AI
- **Smart Validation**: Validates date ranges and ensures check-out is after check-in
- **Dynamic Pricing**: Real-time price calculation based on room type and stay duration
- **Room Type Options**: Classic, Deluxe, Suite, and Duplex rooms with different pricing
- **Error Handling**: Comprehensive error handling for invalid inputs and missing data
- **Confirmation Flow**: User-friendly confirmation process before finalizing booking

## 🏗️ Architecture
User Input → Amazon Lex (NLU) → AWS Lambda (Business Logic) → Response to User

## 🛠️ Technology Stack

- **Frontend/Conversational AI**: Amazon Lex V2
- **Backend Logic**: AWS Lambda (Python 3.9)
- **Programming Language**: Python
- **Date Handling**: Python datetime module

## 📋 Project Structure
hotel-booking-bot/
├── lambda_function.py # Main Lambda function with business logic
├── HOTELBOOKING BOT.pdf # Project documentation and setup guide
└── README.md # Project overview (this file)

## ⚙️ Configuration

### Amazon Lex Bot Setup
- **Bot Name**: `HOTELBOOKINGBOT`
- **Intent**: `BOOKHOTEL`
- **Slots**:
  - `Location` (AMAZON.City) - Destination city
  - `CheckInDate` (AMAZON.Date) - Check-in date
  - `CheckOutDate` (AMAZON.Date) - Check-out date
  - `RoomType` (Custom) - Classic/Deluxe/Suite/Duplex
  - `Guests` (AMAZON.Number) - Number of guests

### Sample Utterances
- "I want to book a hotel!"
- "Reserve a room for me"
- "I need hotel booking"
- "Can you help me find a hotel?"

## 💰 Pricing Model

| Room Type | Price Per Night |
|-----------|-----------------|
| Classic   | $500            |
| Deluxe    | $1000           |
| Suite     | $1500           |
| Duplex    | $2000           |

## 🚀 Lambda Function Features

### Key Functions
- **Slot Extraction**: Safely extracts and interprets slot values from Lex V2 format
- **Date Validation**: Calculates stay duration and validates date ranges
- **Price Calculation**: Computes total cost based on room type and nights
- **Response Formatting**: Returns properly formatted Lex V2 responses

### Error Handling
- `KeyError`: Missing required fields
- `ValueError`: Invalid date ranges
- `Exception`: General error catching with meaningful messages

## 📝 Usage Example

**User**: "I want to book a hotel in Hyderabad from 2025-07-30 to 2025-08-02"

**Bot Response**:
✅ Booking Confirmed!
📍 Location: Hyderabad
🏨 Room Type: Classic
📅 Stay Duration: 3 nights (2025-07-30 to 2025-08-02)
👥 Guests: 2
💵 Total Price: $1500

Type 'YES' to confirm or 'NO' to cancel.

## 🔧 Setup Instructions

1. **Create Lex Bot**: Set up `HOTELBOOKINGBOT` in Amazon Lex console
2. **Configure Intent**: Create `BOOKHOTEL` intent with required slots
3. **Deploy Lambda**: Upload `lambda_function.py` to AWS Lambda
4. **Connect Services**: Link Lambda function to Lex bot in fulfillment section
5. **Build & Test**: Build the bot and test the conversation flow

## 🎯 Key Achievements

- ✅ Fully functional hotel booking system with natural language understanding
- ✅ Real-time price calculation and validation
- ✅ Robust error handling and user-friendly responses
- ✅ Successful integration of Amazon Lex with AWS Lambda
- ✅ Proper AWS service configuration and deployment

## 📞 Support

For questions or issues regarding this project, please refer to the project documentation in `HOTELBOOKING BOT.pdf` or open an issue in the repository.

---

**Developed by Gayathri Sanjana Sri**  
*Cloud Computing Project - Hotel Booking Chatbot*
