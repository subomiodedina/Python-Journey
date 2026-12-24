#trip calculator

def calculate_trip(distance_km, cash_given):
    if distance_km <= 5:
        fare = 300
    elif distance_km <= 15:
        fare = 500
    else:
        fare = 800

    if cash_given < fare:
        shortfall = fare - cash_given
        print(f"Insufficient funds. You need ₦{shortfall} more.")
        return None
    else:
        return cash_given - fare

# Step 3: Wrap inputs in try / except ValueError


distance = int(input('Please input distance: '))
cash = int(input('Please input amount: '))
    
print (calculate_trip(distance, cash))