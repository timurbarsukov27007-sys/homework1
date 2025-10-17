import random
min = int(input("Enter minimal number: "))
max = int(input("Enter maximal number: "))
quantity = int(input("How many numbers? "))
def get_numbers_ticket(min, max, quantity):
    if min>=1 and max<=1000 and min<max:
        if quantity <= (max - min + 1):
            numbers=random.sample(range(min, max+1), k=quantity)
            print(numbers)

        else:
            print("Quantity too large for this range!")
            return

    else:
        print("Error, invalid input")
        return

get_numbers_ticket(min, max, quantity)