


def main():
    user_input = input("Input:")
    print(shorten(user_input))
    

# defining a func named remove vowels
def shorten(sentence):

    # Taking input
    

    # Making a list of vowels
    list = ["a","e","i","o","u"]

    # Using for loop to get all the char of the word
    
    word = ""      
    for s in sentence:
                
                
                    if s.lower() not in list:
                       word += s
    
    return word
    
                

           
           

if __name__ == "__main__" :

    main()