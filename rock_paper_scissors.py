import random 

exit = False
user_points = 0
computer_points = 0

while exit == False:
    options = ["Rock", "Paper", "Scissors"]
    user_input = input("Enter your choice(Rock / Paper/ Scissors / exit): " + "\n")
    computer_input = random.choice(options)


    if user_input == "Rock":
        if computer_input == "Rock":
            print("User input is Rock." + "\n")
            print("Computer input is Rock." + "\n")
            print("It is a tie.")
        elif computer_input == "Paper":
            print("User input is Rock." + "\n")
            print("Computer input is Paper." + "\n")
            print("User Wins!")
            user_points += 1    
        elif computer_input == "Scissors":
            print("User input is Rock." + "\n")
            print("Computer input is Scissors." + "\n")
            print("User Wins!")
            user_points += 1

    elif user_input == "Paper":
        if computer_input == "Rock":
            print("User input is Paper." + "\n")    
            print("Computer input is Rock." + "\n")
            print("Computer Wins!")
            computer_points += 1
        elif computer_input == "Paper":
            print("User input is Paper." + "\n")                          
            print("Computer input is Paper." + "\n")
            print("It is a tie.")  
        elif computer_input == "Scissors":
            print("User input is Paper." + "\n")                        
            print("Computer input is Scissors." + "\n")
            print("Computer wins!")
            computer_points += 1

    elif user_input == "Scissors":
        if computer_input == "Rock":
            print("User input is Scissors." + "\n")            
            print("Computer input is Rock." + "\n")
            print("Computer wins!")
            computer_points += 1
        elif computer_input == "Paper":
            print("User input is Scissors." + "\n")                          
            print("Computer input is Paper." + "\n")
            print("User Wins!")
            user_points += 1  
        elif computer_input == "Scissors":
            print("User input is Scissors." + "\n")                        
            print("Computer input is Scissors." + "\n")
            print("It is a tie.") 

    elif user_input == "exit":
        print("Game Ended...")
        print("Total Score of User: " + str(user_points))
        print("Total Score of Computer: " + str(computer_points))  
        exit = True  

    elif user_input != "Rock" or user_input != "Paper" or user_input != "Scissors" or user_input != "exit":
        print("Invalid Input.")