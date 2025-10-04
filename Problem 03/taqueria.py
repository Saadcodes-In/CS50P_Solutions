def main():
    total_bill()

def total_bill():
        # A dictionary of menu
        menu = {
                "Baja Taco": 4.25,
                "Burrito": 7.50,
                "Bowl": 8.50,
                "Nachos": 11.00,
                "Quesadilla": 8.50,
                "Super Burrito": 8.50,
                "Super Quesadilla": 9.50,
                "Taco": 3.00,
                "Tortilla Salad": 8.00
                    }
        
        total = 0.0        
        while True:

            try:
                # Uppercasing the title of item
                order = input("Item:").title()

                if order in menu:

                    total += menu[order]

                    print(f"Total:${total:.2f}")

                    
            except EOFError:

                print()
                
                break


main()
        
