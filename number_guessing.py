import random   # Import random module to generate random numbers

target = random.randint(1,100)   # Pick a random number between 1 and 100

while True:   # Infinite loop until user guesses correctly or quits
    userchoice = input("Guess the target or Quit : ")   # Take user input
    if (userchoice == "Quit"):   # If user types "Quit", exit loop
        break
    userchoice = int(userchoice)   # Convert input to integer for comparison
    if (userchoice == target):   # Check if guess matches target
        print("Success: correct guess!")   # Correct guess message
        break   # Exit loop after success
    elif (userchoice < target):   # If guess is smaller than target
        print("Your number was too small. Take a bigger number!")
    else:   # If guess is larger than target
        print("Your number was too big. Take a smaller number!") 
        
print("----GAME OVER----")   # End of game message