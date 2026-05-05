import random
secret = random.randint(1, 10)
while True:
    guess = int(input('Guess: '))
    if guess == secret:
        print('Winner! 🎉')
        break
    elif guess > secret:
        print('Too high! 📈')
    else:
        print('Too low! 📉')
