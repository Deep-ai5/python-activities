import random
# giving random number
rand = random.randint(1, 100)
#print(random_number)
x = -1
while x != rand:
    x = int(input("Guess the number!"))
    if x == rand:
        print("Guessed correctly")
        break
    else:
        if rand > x:
                print("Guess Higher!")
        elif rand < x:
                print("Guess Lower!")
        else:
             print("incorrect choice")
        y=int(input("Continue the Game?\n Press 1 to continue & 0 to quit"))
        if y==1:
            z=int(input("Want a hint?\n press 1 for Hint & 0 to continue without hint"))
            if z==1:
                 q = random.randint(1,8)
                 print("Try between,",rand - q,"&",rand + q)
            else:
                pass
        elif y==0:
            print("Exited!")
            break
            
        else:
            print("Invalid choice")
            print("Try again")

