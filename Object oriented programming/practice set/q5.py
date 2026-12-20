# Write a class train which has method to book a ticket, get status, number of seat, and
#  get fare information of train running under Indian Railway.
import random

class train():
    def __init__(self , From , To , seat):
        self.From = From
        self.To =To
        self.seat = seat

    def book_ticket(self):
        print(f"Your ticket from {self.From} to {self.To} is Booked!!")
    
    def get_status(self):
        a = random.randint(1,32)
        hour = random.randint(1, 12)
        minute = random.randint(0, 59)
        period = random.choice(["AM", "PM"])

        print(f"Your train will arrive on {a}th at {hour:02d}:{minute:02d} {period}")

    def number_of_seat(self):
        l = []
        for _ in range(self.seat+1):
            v = random.randint(2 , 50)
            l.append(v)
        
        print(f"Your seat number is: {l}")
    def get_fair(self):
        n = random.randint(400 , 1000)
        print(f"You have booked {self.seat} ticket\nFrom {self.From} To {self.To}\nYour total amount is {self.seat*n}rs ")


z = train('Mumbai' , 'banglore' , 2)

z.book_ticket()
z.get_status()
z.number_of_seat()
z.get_fair()