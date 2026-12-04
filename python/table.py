t= True
while t==True:
    print('number to get multiplied by another number')
    number = int(input())
    print('number to multiply by')
    number2 = int(input())
    for number_of_times in range(1, number2 + 1):
       print(f"{number} * {number_of_times} = {number * number_of_times}")
    t= False