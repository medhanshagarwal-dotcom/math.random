import random
t=0
num = str(random.randint(1,10))
print("Guess a number between 1 to 10, you get 3 tries.")


while True:
    guess=input("Enter a number: ")
    t+=1
    print("Number of turns: ",t)
    if guess==num:
        print("You win")
        break
    elif guess>num:
        print("The number is smaller \n")
    else:
        print("Number is greater")

    if t==3:
        print("You are out of turns")
        print("The number was: ", num)
        break