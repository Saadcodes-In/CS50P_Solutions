# Defining a main func
def main():
# calling a func
    vending_machine()

# defining the func
def vending_machine():
    
    
# intializing a variable to due amount
    amount_due = 50

# using a while loop which is going to run until due amount is greater than zero
    while amount_due > 0:

        print(f"Amount Due: {amount_due}")    

        # Asking the user to insert a coin
        insert = int(input("Insert Coin:"))

        # Using if cond to check the coin 
        if insert == 5 or insert == 10 or insert == 25:

            # subtracting the coin entered from the amount due
            amount_due -= insert

# if the amount due is not greater than zero loop exits

        # converting the amount due to positive
            charge_owed = abs(amount_due)
            print(f"Charge owed:{charge_owed}")     

        
# Calling the function
main()
