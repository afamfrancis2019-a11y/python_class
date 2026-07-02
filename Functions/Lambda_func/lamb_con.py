voteFunc = lambda age : 'You can now vote' if age >= 18 else 'You can not vote!!'
voteRes = voteFunc(2)
print(voteRes)

# Lambda functin can be used to create a functon
# that can be used to check if a number is even or odd
even_odd = lambda num : 'Even' if num % 2 == 0 else 'Odd'
even_odd_res = even_odd(3)
print(even_odd_res)

check_a = lambda name : 'It contains "a"' if 'a' in name else 'It does not contain "a"'
check_a_res = check_a('Kola')
print(check_a_res)