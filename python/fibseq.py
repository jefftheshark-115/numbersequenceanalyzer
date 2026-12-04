f= True
while f==True:
 print("how many values of the fibonacci sequence would you like to see?")
 number_of_values = int(input())
 a, b = 0, 1
 for _ in range(number_of_values):
    print(a, end=" ")
    a, b = b, a + b
 f= False