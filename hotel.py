rooms = []               
guests = []  
bookings = []           
room_history = []        
ROOM_PRICE = 1000

def add_room(room_id):
    if room_id in rooms:
        print(" Room already exists")
    else:
        rooms.append(room_id)
        print("Room added successfully")

def view_available_rooms():
    if rooms:
        print("Available Rooms:", rooms)
    else:
        print("No rooms available")

def register_guest(name):
    if name in guests:
        print("Guest already registered")
    else:
        guests.append(name)
        print("Guest registered successfully")
        
def book_room(name, room_id, days):
    # Check guest registration
    if name not in guests:
        print("Guest not registered")
        return
    for b in bookings:
        if b[0] == name:
            print(f"Guest '{name}' already has a booked room")
            return
    for b in bookings:
        if b[1] == room_id:
            print(f"Room {room_id} is already booked by another guest")
            return
        if room_id not in rooms:
            print(f"Room {room_id} is not available")
            return
    bookings.append((name, room_id, days))
    room_history.append((name, room_id))
    rooms.remove(room_id)
    print(f"Room {room_id} booked successfully for {name}")
    
def checkout_guest(name):
    for b in bookings:
        if b[0] == name:
            rooms.append(b[1])
            bookings.remove(b)
            print(f"Guest {name} checked out from Room {b[1]}")
            return
    print("No booking found for this guest")
    
def generate_bill(name):
    for b in bookings:
        if b[0] == name:
            days = b[2]
            base = days * ROOM_PRICE
            print("\n BILL DETAILS")
            print("Guest:", name)
            print("Days Stayed:", days)
            print("Room Charge:", base)
            return
    print("No active booking found")

def view_all_bookings():
    if bookings:
        print("Current Bookings:")
        for b in bookings:
            print(f"Guest: {b[0]}, Room: {b[1]}, Days: {b[2]}")
    else:
        print("No current bookings")

def search_guest(name):
    for b in bookings:
        if b[0] == name:
            print(f"Guest {name} has booked Room {b[1]}")
            return
    print(f"Guest {name} has no booking")

def view_room_history(room_id):
    found = False
    for h in room_history:
        if h[1] == room_id:
            print(f"Room {room_id} was booked by {h[0]}")
            found = True
    if not found:
        print("No history found for this room")