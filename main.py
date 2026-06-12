import random 

l = ["s","w","g"]
computer = random.choice(l)
you = input("Enter your choice : ")

print(f"Computer chooses : {computer}")

if(computer == you):
    print("Draw")
elif(you not in l):
    print("Invalid input")    
else:
    if(you == "s" and computer  == "w"):
        print("You win!")
    elif(you == "w" and computer == "g"):
        print("You win!")
    elif(you == "g" and computer == "s" ):
        print("You win!")
    else:
        print("You lose!")

