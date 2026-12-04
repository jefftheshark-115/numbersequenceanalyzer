p=True
while p == True: 
  print('Enter the starting number')
  input_number = str(input())
  print('Enter the ending number')
  ending_number = str(input())


  def is_prime_quick(n):
       if n <= 1: 
         return False
       return all(n % i != 0 for i in range(2, int(n**0.5) + 1))
  for i in range(int(input_number), int(ending_number) + 1):
           if is_prime_quick(i):
             print(i)
  p= False