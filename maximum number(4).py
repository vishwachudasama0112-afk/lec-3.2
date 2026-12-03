a=int(input('Enter first number:'))
b=int(input('Enter second number:'))
c=int(input('Enter third number:'))
d=int(input('Enter fourth number:'))

if a>b:
    if a>c:
        if a>d:
            print(a,"is the greatest number")
        else:
            print(d,"is the greatest number")
    else:
        if c>d:
            print(c,"is the greatest number")
        else:
            print(d,"is the greatest number")