# ===================== DATA =====================

movies = ["Avengers Doomsday", "Spider-Man Brand New Day", "AVATAR : FIRE AND ASH", "Thunderbolts"]

day_prices = {
    "mon": 50000,
    "tue": 50000,
    "wed": 50000,
    "thu": 50000,
    "fri": 55000,
    "sat": 60000,
    "sun": 60000
}

snacks = {
    "Popcorn": 30000,
    "French Fries": 35000,
    "Pepsi": 20000,
    "Coffee": 25000,
    "Lemon Tea": 15000,
}

# Create seats A1–E5
seats = {}
for row in ["A", "B", "C", "D", "E"]:
    for col in range(1, 6):
        seats[f"{row}{col}"] = True


# ===================== FUNCTIONS =====================

def show_seats(seats):
    print("\n Seat Layout (O = Available, X = Booked)")
    for row in ["A", "B", "C", "D", "E"]:
        print(row, end=" ")
        for col in range(1, 6):
            seat = f"{row}{col}"
            print("O" if seats[seat] else "X", end=" ")
        print()


# ===================== PROGRAM =====================

print("Welcome to CineTIX")

# Show movies
print("\nAvailable Movies:")
for i, movie in enumerate(movies, 1):
    print(f"{i}. {movie}")

movie_choice = int(input("Choose movie number: "))
movie_name = movies[movie_choice - 1]

# Choose day
day = input("Enter day (mon, tue, wed, thu, fri, sat, sun): ").lower()
while day not in day_prices:
    print("❌ Invalid day")
    day = input("Enter day (mon, tue, wed, thu, fri, sat, sun): ").lower()

ticket_price = day_prices[day]
print(f"Ticket price today: Rp{ticket_price}")

# Ticket quantity
ticket_qty = int(input("Number of tickets: "))
ticket_total = ticket_price * ticket_qty

# Seat selection
selected_seats = []

while len(selected_seats) < ticket_qty:
    show_seats(seats)
    choice = input(
        f"Select seat ({len(selected_seats)+1}/{ticket_qty}): "
    ).upper().strip()

    if choice not in seats:
        print("❌ Invalid seat (example: A1, B3)")
        continue

    if not seats[choice]:
        print(f"❌ Seat {choice} already booked")
        continue

    if choice in selected_seats:
        print(f"❌ Seat {choice} already selected")
        continue

    seats[choice] = False
    selected_seats.append(choice)
    print(f"✅ Seat {choice} selected")

# Food ordering
order_food = {}
food_total = 0

food_choice = input("\nDo you want to order food/drinks? (y/n): ").lower()

if food_choice == "y":
    while True:
        print("\n Snack Menu:")
        for i, snack in enumerate(snacks, 1):
            print(f"{i}. {snack} - Rp{snacks[snack]}")

        snack_num = int(input("Choose snack number (0 to finish): "))
        if snack_num == 0:
            break

        snack_name = list(snacks.keys())[snack_num - 1]
        qty = int(input("Quantity: "))

        order_food[snack_name] = order_food.get(snack_name, 0) + qty
        food_total += snacks[snack_name] * qty
        print(f"✅ {snack_name} added")

# ===================== SUMMARY =====================

grand_total = ticket_total + food_total

print("\n =ORDER SUMMARY= ")
print(f"Movie        : {movie_name}")
print(f"Day          : {day.upper()}")
print(f"Tickets      : {ticket_qty}")
print(f"Seats        : {', '.join(selected_seats)}")
print(f"Ticket Total : Rp{ticket_total}")

if order_food:
    print("Food Order:")
    for item, qty in order_food.items():
        print(f" - {item} x{qty}")
else:
    print("Food Order   : None")

print(f"Food Total   : Rp{food_total}")
print(f"TOTAL PAY    : Rp{grand_total}")

print("\n Thank you for ordering at CineTIX!")
