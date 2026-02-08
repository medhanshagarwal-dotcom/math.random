import random

hand=["rock", "paper", "scissor"]



while True:
    guess=random.choice(hand)
    turn=input("Write your hand(write exit to exit): ")
    print("Computer chose: ",guess)
    if turn=='rock':
        if guess=='rock':
            print("Its a tie")
            print(guess)
        elif guess=='paper':
            print("You lose hahaha")
            print(guess)
        else:
            print("You win")
            print(guess)
    elif turn =='paper':
        if guess=='paper':
            print("Its a tie")
            print(guess)
        elif guess=='scissor':
            print("You lose hahaha")
            print(guess)
        else:
            print("You win")
            print(guess)
    elif turn=='scissor':
        if guess=='scissor':
            print("Its a tie")
            print(guess)
        elif guess=='rock':
            print("You lose hahaha")
            print(guess)
        else:
            print("You win")
            print(guess)
    elif turn=='exit':
        break
    else:
        print("invalid input")
