c= True
while c==True:
 print("Enter a positive integer:")
 n = int(input())
 def collatz_sequence(n):
    sequence = [n]
    for _ in range(n): 
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)

    return sequence
 print("Collatz sequence:", collatz_sequence(n))
 c= False
