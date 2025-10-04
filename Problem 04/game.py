from random import randint 

def main():
    Guessing_game()

def Guessing_game():
    # Running the to get the required Value

    while True:
        try:
            n = int(input( "Level:"))
            if n >= 0:
                break
        except ValueError:
            pass

    # Getting a random value 
    target = randint(1,n)

    # Using the loop to get valid guess value
    while True:
        try:
            guess = int(input("Guess:"))
            if guess < target:
                print("To Small!")
            elif guess > target:
                print("To Large!")
            else:
                print("Just Right")
                break

        except ValueError:
            continue
        
main()
