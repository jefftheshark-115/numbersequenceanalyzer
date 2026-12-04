import math
from unittest import skip
cp= True
while cp==True:
    print('Enter a number to check if it is prime')
    print('Enter "exit" to quit')

    input_number = str(input())
    if not input_number.isdigit() and input_number != 'exit':
        print('Please enter a valid number or "exit" to quit')
        continue
    if input_number == 'exit':
        cp = False
        break


    for numbers in range(2, int(input_number)):


      if int(input_number) % numbers == 0:
            print(f'{input_number} is not a prime number')
            break
    else:
      if int(input_number) == 1 or int(input_number) == 0:
        print(f'{input_number} is not a prime number')
      else:
        print(f'{input_number} is a prime number')