# train.py
seats = 5

def book_ticket(name, source, destination):
    global seats
    if seats > 0:
        seats -= 1
        return True
    else:
        return False

if __name__ == "__main__":
    name = input("Enter passenger name: ")
    source = input("From: ")
    destination = input("To: ")

    if book_ticket(name, source, destination):
        print("Ticket Booked")
        print("Remaining Seats:", seats)
    else:
        print("No seats available")