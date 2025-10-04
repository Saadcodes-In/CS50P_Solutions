def main():
    percentage = convert(fuel_percent)
    print(gauge(percentage))
    while True:
            try:
                fuel_percent = input("Fraction: ")

            except (ValueError,ZeroDivisionError):
                 
                 continue

def convert(fraction):

                x,y = fuel_percent.split("/")
                x = int(x)
                y = int(y)
                if y == 0 and x>y:

                    # This is the condition if it is true the loop will repeat
                    print("Error")

                else:
                    
                    # finding percentage
                    percentage = round((x/y)*100)

                    # Exiting the loop and returning percent
                    return percentage
    
            
                

                

    


def gauge(percentage):
     
     if percentage <= 1:
        return "E"
     elif percentage >= 99:
        return "F"
     else:
        return f"{percentage}%"

    


if __name__ == "__main__":
    main()