import random

restart = True
while restart is True:
    bot = random.randint(1,5)
    user_input = int(input("Guess the No. (1-5): "))
    if user_input == bot:
        print("You won!")
        try_input = str(input("Try Again? Yes or No: "))
        if try_input == str("Yes"):
            restart = True
        if try_input== str("No"):
            restart = False
            break
    else:
        print("Try Again")
