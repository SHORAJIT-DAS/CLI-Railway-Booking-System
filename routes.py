# routes.py

print("ROUTES FILE LOADED")
ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633,
}

TRAIN_TYPES = {
    1: {"name": "Superfast", "speed": 120, "multiplier": 1.5, "surcharge": 100},
    2: {"name": "Express", "speed": 110, "multiplier": 1.25, "surcharge": 50},
    3: {"name": "Fast Passenger", "speed": 90, "multiplier": 1.0, "surcharge": 0},
}

CLASSES = {
    1: {"name": "Sleeper", "multiplier": 1.0, "baggage": 20},
    2: {"name": "AC 3-Tier", "multiplier": 1.5, "baggage": 30},
    3: {"name": "AC 2-Tier", "multiplier": 2.0, "baggage": 40},
}