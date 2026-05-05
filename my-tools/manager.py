while True:
    print('\n--- MY SMART APP ---')
    print('1. Calculator')
    print('2. Secret Notes')
    print('3. Exit')
    choice = input('Choose: ')
    
    if choice == '1':
        a = float(input('Num1: '))
        b = float(input('Num2: '))
        print('Result:', a + b)
    elif choice == '2':
        note = input('New Note: ')
        with open('secret.txt', 'a') as f: f.write('- ' + note + '\n')
        print('Saved!')
    elif choice == '3':
        print('Bye!'); break
    else:
        print('Wrong choice!')
