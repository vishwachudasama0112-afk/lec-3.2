a=int(input("Enter a number:"))
b=int(input("Enter another number:"))
c=int(input("Enter a third number:"))

if a<b :
    if a<c:
        print(a,"is the smallest number")
    else:
        print(c,"is the smallest number")
else:
    if b<c:
        print(b,"is the smallest number")
    else:
        print(c,"is the smallest number")