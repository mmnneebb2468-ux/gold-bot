password = ''
while password != '1234':
    password = input('Enter Secret Code: ')
    if password == '1234':
        print('Access Granted! Welcome Boss! 😎')
    else:
        print('Wrong Code! Try again.. ❌')
