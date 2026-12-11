import random

choices = ["Rock", "Paper", "Scissors"]

while True:
  bot_choice = random.choice(choices)
  user_input = input("Rock, Paper, Scissors: ").strip().capitalize()

  if user_input not in choices:
    print("Invalid choice. Please enter Rock, Paper, or Scissors.\n")
    continue

  print(f"\nYou chose {user_input}, and the computer chose {bot_choice}.\n")

  if bot_choice == user_input:
    print(f"It's a tie, both players used {user_input}")
  elif user_input == "Rock":
    if bot_choice == "Scissors":
      print("Rock beats Scissors, You win!")
    else:
      print("Paper beats Rock, You Lose!")
  elif user_input == "Paper":
    if bot_choice == "Rock":
      print("Paper beats Rock, You win!")
    else:
      print("Scissors beat Paper, You Lose!")
  elif user_input == "Scissors":
    if bot_choice == "Paper":
      print("Scissors beats Paper, You win!")
    else:
      print("Rock beats Scissors, You Lose!")

  play_again = input("\nPlay again? [Y/N]: ").strip().lower()
  if play_again == "n":
    break
  elif play_again != "y":
    print("Unrecognized input—ending game.")
    break