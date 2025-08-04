import random
import math
txt="Welcome to two-players GUESSING GAME"
print(txt.center(150,"="))

def give_hint(guess,secret_num):
  diff=abs(guess - secret_num)
  if guess < secret_num:
    if diff <= 5:
      return "Too Low, but you're very close"
    elif diff <=15:
      return "Too Low, but you're getting closer"
    else:
      return "Too Low by far!"
  else:
    if diff <= 5:
      return "Too High, but you're very close"
    elif diff <= 15:
      return "Too High, but you're getting closer"
    else:
      return "Too High by far!"


def valid(player_name):
  while True:
    guess=input(f"{player_name}, enter your guess: ").strip()
    if guess.isdigit():
      return int(guess)
    print("Invalid input! Please enter a valid number.\n")

def two_players_competition():
  print("== 2 PLAYER NUMBER GUESSING COMPETITION == ")
  lower_limit = 1
  upper_limit = 100
  secret_num = random.randint(lower_limit,upper_limit)
  total_trials = 10
  print(f"\n I have chosen a number between {lower_limit} and {upper_limit}","Each player has 5 trials to guess the number.LET'S FIRE IT UP",sep="\n",end="\n")
  
  c1=0           # counter for turns
  c2=0 
  
  for i in range(1,total_trials + 1):
    if i % 2 == 1:
      print(f"Trial {i}/10 - Player 1") 
      if c1 >= 5:
        print("Player 1 has no more trial(s) left!\n")
        continue
      guess = valid("Player 1")
      c1+=1
      player="Player 1"
    else:
      print(f"Trial {i}/10 - Player 2")
      if c2 >= 5:
        print("Player 2 has no more trial(s) left!\n")
        continue
      guess = valid("Player 2")
      c2+=1
      player="Player 2"
    if guess == secret_num:
      print(f"{player} wins! Congratulations, you got the right guess : {secret_num}")
      return
    else:
      hint = give_hint(guess,secret_num)
      print(f"{hint}\n")
  print(f"Both players used all their trials. The correct guess is: {secret_num}")  
  
  
  
two_players_competition()