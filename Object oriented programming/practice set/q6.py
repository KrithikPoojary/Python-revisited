# Can you change the self parameter inside the class to something else? 
# Say krithik try changing self to SLF or krithik and see the effect.


from random import randint

class train():
    def __init__(self , naveen ):
        self.naveen = naveen

    def book(self , frm , to):
        print(f"In train {self.naveen} your train is booked {frm} to {to} ")
    def get_status(self):
        print(f"Your train {self.naveen} is on time.")
    def get_fair(self , frm , to):
        print(f"Your train {self.naveen} , the fair from {frm} to {to} is {randint(500,600)}/-")
    

urs = train(12446019)
urs.book("thane" , "udupi")
urs.get_status()
urs.get_fair("thane" , "udupi")

'''
Yes we did change from train_no to naveen it 
doesnot even care bro , but the readabilty of code is affected.
'''
