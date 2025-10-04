def main():

    Grocery_list()
    
def Grocery_list():

    # This is an empty list where items are going to be stored
    items = {}

    while True:

        try:

            # Removing spaces and uppercasing input
            item = input("").strip().upper()

            # if the item exists then add +1
            items[item] = items.get(item,0)+1

        # This EOF  is used to end the loop
        except EOFError:
            print()
            
            break
    # Sorting items alphabetically
    for item in sorted(items):
        
        print(f"{items[item]} {item}")

    
    
    
    

main()
    
