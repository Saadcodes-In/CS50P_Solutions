import inflect

p = inflect.engine()

def main():
    good_bye()

def good_bye():
    # Taking an empty list to store values

    names = [] 
    # Making loop to take inputs  

    while True:
        try:
            name = input("Name:").strip()

            # To add the names in the list
            names.append(name)
        
        except EOFError:
            break

    # Formatting names to add comma after two names
    formatted_names = p.join(names)

    print(f"Adieu,adieu to {formatted_names}")

main()