
def main():
    fruit_to_calories()
# defining a func
def fruit_to_calories():
    # Taking input from the consumer
    consumer = input("Item:").capitalize()

    # Making a dictionary
    fruits = {
        "Apple" : 130 ,
        "Avacado" : 50 ,
        "Banana" : 110 ,
        "cantaloupe" : 50 ,
        "Grapefruit" : 60 ,
        "Grapes" : 90 ,
        "Honeydewmelon" : 50 ,
        "Kiwifruit" : 90 ,
        "Lemon" : 15 ,
        "Lime" : 20 ,
        "Nectarine" : 60 ,
        "Orange" : 80 ,
        "Peach" : 60 ,
        "Pear" : 100 ,
        "Pineapple" : 50 ,
        "Plums" : 70 ,
        "Strawberries" : 50 ,
        "Sweetcherries" : 100 ,
        "Watermelon" : 80
 }
    # Checking if the item exists in the dict
    if consumer in fruits:
     print(f"Calories:{fruits[consumer]}")
     
    else:
       print("Not in list")

main()