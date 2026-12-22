#Weather Travel Planner

distance_mi = 0
is_raining = True
has_bike = False
has_car = True
has_ride_share_app = True

if distance_mi == 0:
    print(False)

elif distance_mi <= 1 and is_raining:
    print(False)

elif distance_mi <= 1 and not is_raining:
    print(True)

elif distance_mi == 0 or 0.0:
    print(False)

elif distance_mi > 1 and distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)

elif distance_mi > 6:
    if has_ride_share_app or has_car:
        print(True)
    else:
        print(False)