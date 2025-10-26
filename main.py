class num:
    def __init__ (self, number):
        self.number = number
    def odd_or_even(self):
        if self.number % 2 == 0:
            print("Number is even.")
        else:
            print("Number is odd.")


choose = int(input("Enter a number: "))
a = num(choose)
    
a.odd_or_even()