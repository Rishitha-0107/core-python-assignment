def book_seat(bs,ts,sno):
    if sno<1 or sno>ts:
        print(f"Seat {sno} is invalid.")
    elif sno in bs:
        print(f"Seat {sno} is already booked.")
    else:
        bs.append(sno)
        print(f"Seat {sno} booked successfully.")
    return bs
def cancel_seat(bs,sno):
    if sno in booked_seats:
        booked_seats.remove(sno)
        print(f"Seat {sno} cancelled successfully.")
    else:
        print(f"Seat {sno} was not booked.")
    return booked_seats
def get_available_seats(bs,ts):
    return [seat for seat in range(1,ts+1) if seat not in bs]
# -------- Main Execution --------
if __name__ == "__main__":
    ts=10
    bs=[2, 5, 7]
    bno=3   
    cno= 5
    booked_seats=book_seat(bs,ts,bno)
    booked_seats=cancel_seat(bs,cno)
    a=get_available_seats(bs,ts)
    print("Available seats:",a)
