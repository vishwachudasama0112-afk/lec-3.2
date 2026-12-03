print('1.sandwich')
print('2.burger')
print('3.pizza')

match int(input('Enter your choice:')):
    case 1:
        print('You have ordered a sandwich')
    case 2:
        print('You have ordered a burger')
    case 3:
        print('You have ordered a pizza')
match 'choice':
    case 1:
        print('You have ordered a sandwich')
        print('1.veg sandwich')
        print('2.grilled sandwich')
        match int(input('Enter your choice:')):
            case 1:
                print('You have ordered a veg sandwich')
            case 2:
                print('You have ordered a grilled sandwich')
            case _:
                print('Invalid choice')
    case 2:
        print('You have ordered a burger')
        print('1.veg burger')
        print('2.aloo tikki burger')
        print('3.cheese burger')
        match int(input('Enter your choice:')):
            case 1:
                print('You have ordered a veg burger')
            case 2:
                print('You have ordered a aloo tikki burger')
            case _:
                print('Invalid choice')
    case 3:
        print('You have ordered a pizza')
        print('1.veg pizza')
        print('2.cheese pizza')
        print('3.thin crust pizza')
        match int(input('Enter your choice:')):
            case 1:
                print('You have ordered a veg pizza')
            case 2:
                print('You have ordered a cheese pizza')
            case _:
                print('Invalid choice')

