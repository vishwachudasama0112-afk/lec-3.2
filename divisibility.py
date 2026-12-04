for i in range(1,51):
    if i %2 ==0 and i %3==0:
        print('divisible by both')
    elif i %2==0:
        print('divisible by 2')
    elif i %3==0:
        print('divisible by 3')
else:
    print('not divisible by both')