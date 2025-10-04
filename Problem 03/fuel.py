def main():
    # The function is equal to fuel
    fuel = get_percentage()
    if fuel <= 1:
        print("E")
    elif fuel >= 99:
        print("F")
    else:
        print(f"{fuel}%")

def get_percentage():
    # The loop continous until the condition is True
    while True:
            # It try and will rerun if there is a error
            try:
                fuel_percent = input("Fraction:")
                # This splits the input into two variables x and y

                x,y = fuel_percent.split("/")
                # Converts strings into integers
                x = int(x)
                y = int(y)

                if y == 0 or x>y:

                    # This is the condition if it is true the loop will repeat
                    continue

                else:
                    
                    # finding percentage
                    percent = round((x/y)*100)

                    # Exiting the loop and returning percent
                    return percent
                
            except (ValueError,ZeroDivisionError):
                 
                 continue
            
    
main()
        
