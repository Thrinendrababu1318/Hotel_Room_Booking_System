from hotel import add_room, view_available_rooms, register_guest, book_room, checkout_guest, generate_bill, view_all_bookings, search_guest, view_room_history  
import hotel
def main():
    print("$" * 50)
    print("         Welcome to MET Hotel")
    print("$" * 50)

    while True:
        print("""
1. Add Room
2. View Available Rooms
3. Register Guest
4. Book Room
5. Check-out Guest
6. Generate Bill
7. View All Current Bookings
8. Search Guest
9. View Room History
10. Exit
        """)

        choice = int(input("Enter choice: "))
        if choice == 1:
            room_id = int(input("Enter room id: "))
            hotel.add_room(room_id)
        elif choice == 2:
            hotel.view_available_rooms()
        elif choice == 3:
            name = input("Enter guest name: ")
            hotel.register_guest(name)
        elif choice == 4:
            name = input("Guest name: ")
            room_id = int(input("Room id: "))
            days = int(input("Number of days: "))
            hotel.book_room(name, room_id, days)
        elif choice == 5:
            name = input("Guest name: ")
            hotel.checkout_guest(name)
        elif choice == 6:
            name = input("Guest name: ")
            hotel.generate_bill(name)
        elif choice == 7:
            hotel.view_all_bookings()
        elif choice == 8:
            name = input("Guest name: ")
            hotel.search_guest(name)
        elif choice == 9:
            room_id = int(input("Room id: "))
            hotel.view_room_history(room_id)
        elif choice == 10:
            print("Thank you! Exiting system.")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()