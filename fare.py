# fare.py

def final_fare(distance, age, train, travel_class, baggage):
    # Fallback default values in case user selects an invalid train or class
    if train is None:
        train = {"multiplier": 1.0, "surcharge": 0}
    if travel_class is None:
        travel_class = {"multiplier": 1.0, "baggage": 15}

    base_rate_per_km = 1.2
    
    # Base calculation
    base_fare = distance * base_rate_per_km
    train_fare = (base_fare * train["multiplier"]) + train["surcharge"]
    total_fare = train_fare * travel_class["multiplier"]

    # Concessions based on age
    if age <= 12:
        total_fare *= 0.5  # 50% discount for children <= 12
    elif age >= 60:
        total_fare *= 0.7  # 30% discount for senior citizens >= 60

    # Extra baggage calculation
    allowed_baggage = travel_class["baggage"]
    if baggage > allowed_baggage:
        extra_baggage_charge = (baggage - allowed_baggage) * 15 # ₹15 per extra kg
        total_fare += extra_baggage_charge

    return total_fare