# 🚆 CLI Railway Booking System

A Python-based command-line interface (CLI) application for simulating a railway ticket booking system. The application handles route distances, train classes, age-based concessions, and excess baggage handling to calculate comprehensive ticket fares.

## 🚀 Features

- **Route Selection:** Search pre-defined routes between major Indian cities (e.g., New Delhi, Mumbai, Kolkata, Chennai, Hyderabad).
- **Dynamic Multipliers:** Choose from `Superfast`, `Express`, or `Fast Passenger` trains, each affecting the base fare depending on speed/surcharges.
- **Class-based Pricing:** Fare multipliers and varying free baggage allowances depending on the chosen travel class (Sleeper, AC 3-Tier, AC 2-Tier).
- **Smart Concessions:** 
  - Automatically calculates a 50% discount for children (12 and under).
  - Automatically calculates a 30% discount for senior citizens (60 and above).
- **Excess Baggage Fees:** Extracts penalty fees for baggage that proceeds over the prescribed allowance of the current travel class.
- **Promo Codes:** Built-in promo code support (e.g., `ADG20` for 20% off or `WINTER500` for ₹500 off) applied to the final bill.
- **Robust Inputs:** Will not crash on incorrect inputs (like accidentally typing text instead of navigating by numbers).

## 📂 Project Structure

- `main.py`: The entry point of the application. Handles user interaction and the main booking flow.
- `routes.py`: Defines system constants—such as tracked routes, distance records, train definitions, and travel classes.
- `fare.py`: The master calculation engine; computes ticket parameters factoring in base rates, multipliers, deductions, and luggage.
- `models.py`: Defines the `Passenger` structure for clean data mapping.
- `utils.py`: Reusable safety utility loops for interacting seamlessly with user integer/float inputs.

## 💻 How to Run

1. Ensure you have Python installed on your system.
2. Open your terminal and navigate to the project directory:
   ```bash
   cd "CLI Railway BOOKING System/Railway_Booking"
   ```
3. Run the Python application:
   ```bash
   python main.py
   ```
4. Follow the interactive prompts in your console to complete a booking.

## 🎟️ Example Promos

- `ADG20`: Gives a 20% flat discount on the final subtotal.
- `WINTER500`: Deducts a flat ₹500 from the final bill.

---
*Built for the command line with Python.*
