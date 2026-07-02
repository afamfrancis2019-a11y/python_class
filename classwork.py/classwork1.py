num = [7 , 2, 8, 9,3,10]
print(num)

total = sum(num)
print(total)

##seperating odd and even numbers
    
even = [ n for n in num if n % 2== 0]
odd = [ n for n in num if n % 2 != 0]

print(even)
print (odd)
