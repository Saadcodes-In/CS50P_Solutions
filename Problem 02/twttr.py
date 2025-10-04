def main():
    remove_vowels()

# defining a func named remove vowels
def remove_vowels():

    # Taking input
    sentence = input("Input:")

    # Making a list of vowels
    list = ["a","e","i","o","u"]

    # Using for loop to get all the char of the word
    for s in sentence:
        
        # using if statement to find vowels
        if s.lower() not in list:
           
           print(s,end="")

    
main()