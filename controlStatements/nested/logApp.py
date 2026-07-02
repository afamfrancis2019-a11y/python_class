### Example 1
user_age = 20
is_nigerian = True

if user_age >= 18 :
    if is_nigerian:
       print('You can now vote')
    else:
       print('You are not a nigerian')
else:
    print('You are not qualified to vote')

### Example 2
user_email = 'abcd@gmail.com'
user_pw = 'abcd1234'

if user_email == 'abcd@gmail.com' and user_pw == 'abcd1234':
    print('You have logged in successfully')
else :
    print('Please, Check your details')