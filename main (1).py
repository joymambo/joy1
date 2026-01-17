import random
numbers =[]
for i in range (22):
    numbers.append(random.randint(1,100))
    
odd = []
even = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)
        
print("All numbers:",numbers)
print("Even numbers:",even)
print("Odd numbers:",odd)