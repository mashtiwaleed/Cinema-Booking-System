import json
import os
import random

FILE_NAME = os.path.join(os.path.dirname(__file__), "cinema_booking.json")

movies = {
    "Avatar": {
        "times": ["12:00", "15:00", "18:00"],
        "price": 10,
        "category": "Sci-Fi",
        "ratings": []
    },
    "Titanic": {
        "times": ["13:00", "16:00", "20:00"],
        "price": 8,
        "category": "Drama",
        "ratings": []
    },
    "Batman": {
        "times": ["14:00", "17:00", "21:00"],
        "price": 12,
        "category": "Action",
        "ratings": []
    }
}

seats = [
    "A1", "A2", "A3", "A4", "A5",
    "B1", "B2", "B3", "B4", "B5",
    "C1", "C2", "C3", "C4", "C5"
]

halls = ["Hall 1", "Hall 2", "Hall 3"]

snack_menu = {
    "1": {"name": "Popcorn", "price": 5},
    "2": {"name": "Cola", "price": 3},
    "3": {"name": "Nachos", "price": 7}
}


def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            pass

    return {
        "bookings": [],
        "next_booking_id": 1,
        "users": {},
        "loyalty_points": {}
    }


def save_data(bookings, next_booking_id, users, loyalty_points):
    data = {
        "bookings": bookings,
        "next_booking_id": next_booking_id,
        "users": users,
        "loyalty_points": loyalty_points
    }

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


def show_seat_map(booked_seats):
    print("\nSeat Map:")

    for seat in seats:
        status = "X" if seat in booked_seats else "O"
        print(f"{seat}({status})", end=" ")

        if seat.endswith("5"):
            print()


def get_booked_seats(selected_movie, selected_time, selected_hall, selected_date):
    booked_seats = []

    for booking in bookings:
        if (
            booking["movie"] == selected_movie
            and booking["time"] == selected_time
            and booking["hall"] == selected_hall
            and booking["date"] == selected_date
        ):
            for seat in booking["seats"]:
                booked_seats.append(seat)

    return booked_seats


def print_invoice(booking):
    print("\n========== CINEMA INVOICE ==========")
    print("Booking Code:", booking["booking_code"])
    print("Booking ID:", booking["id"])
    print("Customer:", booking["name"])
    print("Movie:", booking["movie"])
    print("Category:", movies[booking["movie"]]["category"])
    print("Date:", booking["date"])
    print("Time:", booking["time"])
    print("Hall:", booking["hall"])
    print("Seats:", ", ".join(booking["seats"]))
    print("Ticket Type:", booking["ticket_type"])
    print("Tickets:", booking["quantity"])

    if booking["snacks"]:
        print("Snacks:", ", ".join(booking["snacks"]))
    else:
        print("Snacks: None")

    print("Discount:", booking["discount"], "$")
    print("Total Price:", booking["price"], "$")
    print("Payment Method:", booking["payment_method"])
    print("Payment Status:", booking["payment_status"])
    print("Paid Amount:", booking["paid_amount"], "$")
    print("Change:", booking["change"], "$")
    print("====================================")


data = load_data()
bookings = data["bookings"]
next_booking_id = data["next_booking_id"]
users = data["users"]
loyalty_points = data["loyalty_points"]

while True:
    print("\n--- Cinema Booking System ---")
    print("1. Show Movies")
    print("2. Book Ticket")
    print("3. Show Bookings")
    print("4. Cancel Booking")
    print("5. Show Available Seats")
    print("6. Search Booking")
    print("7. Rate Movie")
    print("8. Admin Panel")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Movies:")
        for movie, info in movies.items():
            print(f"- {movie} | {info['category']} | ${info['price']}")

    elif choice == "2":
        name = input("Enter your name: ")

        movie_list = list(movies.keys())

        print("\nMovies:")
        for i, movie in enumerate(movie_list, 1):
            print(f"{i}. {movie} | {movies[movie]['category']} | ${movies[movie]['price']}")

        movie_choice = int(input("Choose movie number: "))
        selected_movie = movie_list[movie_choice - 1]

        selected_date = input("Enter date (YYYY-MM-DD): ")

        print("\nShow Times:")
        for i, time in enumerate(movies[selected_movie]["times"], 1):
            print(f"{i}. {time}")

        time_choice = int(input("Choose time number: "))
        selected_time = movies[selected_movie]["times"][time_choice - 1]

        print("\nHalls:")
        for i, hall in enumerate(halls, 1):
            print(f"{i}. {hall}")

        hall_choice = int(input("Choose hall number: "))
        selected_hall = halls[hall_choice - 1]

        print("\nTicket Types:")
        print("1. Adult")
        print("2. Child")
        print("3. VIP")

        ticket_choice = input("Choose ticket type: ")

        if ticket_choice == "1":
            ticket_type = "Adult"
            ticket_price = movies[selected_movie]["price"]
        elif ticket_choice == "2":
            ticket_type = "Child"
            ticket_price = movies[selected_movie]["price"] * 0.5
        elif ticket_choice == "3":
            ticket_type = "VIP"
            ticket_price = movies[selected_movie]["price"] * 2
        else:
            print("Invalid ticket type!")
            continue

        snacks = []
        snacks_price = 0

        print("\nAdd Snacks?")
        print("1. Popcorn ($5)")
        print("2. Cola ($3)")
        print("3. Nachos ($7)")
        print("4. No Thanks")

        while True:
            snack_choice = input("Choose snack (0 to finish): ")

            if snack_choice in snack_menu:
                snacks.append(snack_menu[snack_choice]["name"])
                snacks_price += snack_menu[snack_choice]["price"]
            elif snack_choice == "4" or snack_choice == "0":
                break
            else:
                print("Invalid choice")

        discount = 0
        code = input("\nEnter discount code or press Enter: ")

        if code.upper() == "STUDENT10":
            discount = 10
            print("Student discount applied!")
        elif code.upper() == "VIP20":
            discount = 20
            print("VIP discount applied!")
        elif code.upper() == "ADULT10":
            discount = 10
            print("Adult discount applied!")
        elif code == "":
            pass
        else:
            print("Invalid discount code.")

        booked_seats = get_booked_seats(selected_movie, selected_time, selected_hall, selected_date)
        show_seat_map(booked_seats)

        quantity = int(input("\nHow many tickets? "))
        selected_seats = []

        for i in range(quantity):
            seat = input(f"Enter seat {i + 1}: ").upper()

            if seat not in seats:
                print("Invalid seat number!")
                selected_seats = []
                break

            if seat in booked_seats:
                print("Seat already booked!")
                selected_seats = []
                break

            if seat in selected_seats:
                print("You already selected this seat!")
                selected_seats = []
                break

            selected_seats.append(seat)

        if len(selected_seats) != quantity:
            continue

        total_price = (quantity * ticket_price) + snacks_price - discount

        if total_price < 0:
            total_price = 0

        print("\nPayment Methods:")
        print("1. Cash")
        print("2. Card")
        print("3. Online")

        payment_choice = input("Choose payment method: ")

        if payment_choice == "1":
            payment_method = "Cash"
        elif payment_choice == "2":
            payment_method = "Card"
        elif payment_choice == "3":
            payment_method = "Online"
        else:
            print("Invalid payment method!")
            continue

        print("Total amount:", total_price, "$")
        paid_amount = float(input("Enter paid amount: "))

        if paid_amount < total_price:
            print("Payment failed! Not enough money.")
            continue

        change = paid_amount - total_price
        payment_status = "Paid"

        booking_code = "BK-" + str(random.randint(100000, 999999))

        booking = {
            "id": next_booking_id,
            "booking_code": booking_code,
            "name": name,
            "movie": selected_movie,
            "date": selected_date,
            "time": selected_time,
            "hall": selected_hall,
            "ticket_type": ticket_type,
            "seats": selected_seats,
            "quantity": quantity,
            "snacks": snacks,
            "discount": discount,
            "payment_method": payment_method,
            "paid_amount": paid_amount,
            "change": change,
            "payment_status": payment_status,
            "price": total_price
        }

        bookings.append(booking)

        earned_points = int(total_price)
        loyalty_points[name] = loyalty_points.get(name, 0) + earned_points

        next_booking_id += 1
        save_data(bookings, next_booking_id, users, loyalty_points)

        print("\nTicket booked successfully!")
        print("Your Booking ID is:", booking["id"])
        print("Your Booking Code is:", booking_code)
        print("You earned", earned_points, "loyalty points!")

        print_invoice(booking)

    elif choice == "3":
        if len(bookings) == 0:
            print("No bookings found.")
        else:
            print("\nAll Bookings:")
            for booking in bookings:
                print(
                    f"ID: {booking['id']} | "
                    f"Code: {booking['booking_code']} | "
                    f"Name: {booking['name']} | "
                    f"Movie: {booking['movie']} | "
                    f"Date: {booking['date']} | "
                    f"Time: {booking['time']} | "
                    f"Hall: {booking['hall']} | "
                    f"Seats: {', '.join(booking['seats'])} | "
                    f"Price: {booking['price']}$ | "
                    f"Payment: {booking['payment_status']}"
                )

    elif choice == "4":
        booking_id = int(input("Enter Booking ID to cancel: "))

        found = False

        for booking in bookings:
            if booking["id"] == booking_id:
                bookings.remove(booking)
                save_data(bookings, next_booking_id, users, loyalty_points)
                found = True
                print("Booking cancelled successfully!")
                break

        if not found:
            print("Booking not found.")

    elif choice == "5":
        movie_list = list(movies.keys())

        print("\nMovies:")
        for i, movie in enumerate(movie_list, 1):
            print(f"{i}. {movie}")

        movie_choice = int(input("Choose movie number: "))
        selected_movie = movie_list[movie_choice - 1]

        selected_date = input("Enter date (YYYY-MM-DD): ")

        print("\nShow Times:")
        for i, time in enumerate(movies[selected_movie]["times"], 1):
            print(f"{i}. {time}")

        time_choice = int(input("Choose time number: "))
        selected_time = movies[selected_movie]["times"][time_choice - 1]

        print("\nHalls:")
        for i, hall in enumerate(halls, 1):
            print(f"{i}. {hall}")

        hall_choice = int(input("Choose hall number: "))
        selected_hall = halls[hall_choice - 1]

        booked_seats = get_booked_seats(selected_movie, selected_time, selected_hall, selected_date)
        show_seat_map(booked_seats)

        print("Remaining seats:", len(seats) - len(booked_seats))

    elif choice == "6":
        search_value = input("Enter Booking ID or Booking Code: ")

        found = False

        for booking in bookings:
            if str(booking["id"]) == search_value or booking["booking_code"] == search_value:
                found = True
                print_invoice(booking)
                break

        if not found:
            print("Booking not found.")

    elif choice == "7":
        movie_list = list(movies.keys())

        print("\nMovies:")
        for i, movie in enumerate(movie_list, 1):
            print(f"{i}. {movie}")

        movie_choice = int(input("Choose movie number to rate: "))
        selected_movie = movie_list[movie_choice - 1]

        rating = int(input("Rate movie from 1 to 10: "))

        if rating < 1 or rating > 10:
            print("Invalid rating.")
        else:
            movies[selected_movie]["ratings"].append(rating)
            print("Thanks for rating!")

    elif choice == "8":
        password = input("Enter admin password: ")

        if password != "admin123":
            print("Wrong password!")
            continue

        while True:
            print("\n--- Admin Panel ---")
            print("1. Add Movie")
            print("2. Add Show Time")
            print("3. Delete Movie")
            print("4. Revenue Dashboard")
            print("5. Movie Ratings")
            print("6. Loyalty Points")
            print("7. Back")

            admin_choice = input("Enter your choice: ")

            if admin_choice == "1":
                movie_name = input("Enter new movie name: ")
                category = input("Enter movie category: ")
                price = float(input("Enter ticket price: "))

                movies[movie_name] = {
                    "times": [],
                    "price": price,
                    "category": category,
                    "ratings": []
                }

                print("Movie added successfully!")

            elif admin_choice == "2":
                movie_list = list(movies.keys())

                for i, movie in enumerate(movie_list, 1):
                    print(f"{i}. {movie}")

                movie_choice = int(input("Choose movie number: "))
                selected_movie = movie_list[movie_choice - 1]

                new_time = input("Enter new show time: ")
                movies[selected_movie]["times"].append(new_time)

                print("Show time added successfully!")

            elif admin_choice == "3":
                movie_list = list(movies.keys())

                for i, movie in enumerate(movie_list, 1):
                    print(f"{i}. {movie}")

                movie_choice = int(input("Choose movie number to delete: "))
                selected_movie = movie_list[movie_choice - 1]

                del movies[selected_movie]

                bookings = [
                    booking for booking in bookings
                    if booking["movie"] != selected_movie
                ]

                print("Movie deleted successfully!")

            elif admin_choice == "4":
                total_revenue = 0
                total_tickets = 0

                movie_count = {}
                hall_count = {}

                for booking in bookings:
                    total_revenue += booking["price"]
                    total_tickets += booking["quantity"]

                    movie_count[booking["movie"]] = movie_count.get(booking["movie"], 0) + 1
                    hall_count[booking["hall"]] = hall_count.get(booking["hall"], 0) + 1

                print("\n--- Revenue Dashboard ---")
                print("Total Revenue:", total_revenue, "$")
                print("Tickets Sold:", total_tickets)

                if movie_count:
                    print("Most Popular Movie:", max(movie_count, key=movie_count.get))

                if hall_count:
                    print("Most Popular Hall:", max(hall_count, key=hall_count.get))

            elif admin_choice == "5":
                print("\n--- Movie Ratings ---")
                for movie, info in movies.items():
                    if info["ratings"]:
                        avg = sum(info["ratings"]) / len(info["ratings"])
                        print(f"{movie}: {avg:.1f}/10")
                    else:
                        print(f"{movie}: No ratings yet")

            elif admin_choice == "6":
                print("\n--- Loyalty Points ---")
                for customer, points in loyalty_points.items():
                    print(f"{customer}: {points} points")

            elif admin_choice == "7":
                break

            else:
                print("Invalid admin choice!")

    elif choice == "9":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")