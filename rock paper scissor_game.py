import random
while True:
    #Computer's Choice "rand"
    rand=random.randint(1,3)
    #user input
    print('Choose Rock,Paper, Scissor',"(r/p/s)")

    x=str(input("Enter your choice:"))
    #converter 1: "✊", 2: "✋", 3: "✌️"
    y= -1
    if x=="r":
        y=1
    elif x=="p":
        y=2
    elif x=="s":
        y=3
    else:
        print("Please enter a valid choice")

    if rand== y:
        print("Computer's Choice:",x)
        print("Draw")
        
    else:
        pass

    if y==1:
        if rand ==2:
            print("Computer's choice:✋")
            print("Your Choice:✊")
            print("You lose")
        elif rand == 3:
            print("Computer's choice:✌️")
            print("Your Choice:✊")           
            print("You WON!")
        
    if y==2:
        if rand == 1:
            print("Computer's choice:✊")
            print("Your Choice:✋")
            print("You WON!")
            
        elif rand== 3:
            print("Computer's choice:✌️")
            print("Your Choice:✋")
            print("You Lose")
    if y==3:
        if rand==1:
            print("Computer's choice:✊")
            print("Your Choice:✌️")
            print("You lose")
        elif rand==2:
            print("Computer's choice:")
            print("Your Choice:✌️")
            print("You WON!")

    while True:
        choice = input("Press 1 to continue, 0 to quit: ")
        if choice == '1':
            break  
        elif choice == '0':
            print("Thanks for playing!")
            exit()
        else:
            print("Invalid input. Please press 1 or 0.")
        


