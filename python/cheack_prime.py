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
 
    def is_prime_quick(n):
       if n <= 1: 
         return False
       return all(n % i != 0 for i in range(2, int(n**0.5) + 1))

    for i in range(1, int(input_number) + 1):
      if is_prime_quick(i):
          number = i

    if input_number == '1':
     print('it is not a prime number')

    for numbers in range(2, int(input_number)):


      if int(input_number) % numbers == 0:
            print(f'{input_number} is not a prime number')
            break
    else:
      if int(input_number) == 1:
        skip
      else:
        print(f'{input_number} is a prime number')