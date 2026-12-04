m=True



while m==True:
     print('what would you like to pick as your option')
     print('Check all the prime numbers up to a given number write "primes"')
     print('Check if a number is prime write "prime"')
     print('Get a multiplication table write "table"')
     print('Get the fibonacci sequence write "fibseq"')
     print('Get the collatz sequence write "collatz"')
     print('To exit the program write "exit"')
     user_input = input().lower()
     if user_input not in ['prime', 'primes', 'table', 'fibseq', 'collatz', 'collatz sequence', 'exit', 'check prime', 'all primes', 'multiplication table', 'multiplication', 'fibonacci', 'fibonacci sequence']:
         print('Please enter a valid option')
         continue
     elif user_input == 'prime' or user_input == 'check prime':
         from cheack_prime import *
     elif user_input == 'primes' or user_input == 'all primes':
         from primes import *
     elif user_input == 'table' or user_input == 'multiplication table' or user_input == 'multiplication':
         from table import *
     elif user_input == 'fibseq' or user_input == 'fibonacci' or user_input == 'fibonacci sequence':
         from fibseq import *
     elif user_input == 'collatz' or user_input == 'collatz sequence':
         from collatz import *
     elif user_input == 'exit':
         m=False
        
