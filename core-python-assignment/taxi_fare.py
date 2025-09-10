def calculate_fare(distance):
    base_fare=50
    distance_fare=10 * distance
    return base_fare+distance_fare
# -------- Main Execution --------
if __name__ == "__main__":
    trips=eval(input("trips: "))
    total_fare=0
    for i, dist in enumerate(trips,start=1):
        fare = calculate_fare(dist)
        print(f"Trip {i}: ${fare}")
        total_fare+=fare
    print(f"Total Fare: ${total_fare}")
