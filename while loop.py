number=None
jackpot=0
while number != jackpot :
    number=int(input("Enter a number: "))
    if number != jackpot:
        print("Try again")
else:
    print("You won the jackpot!")