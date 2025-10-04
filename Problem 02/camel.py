
# Taking input from the user in camel case
name = input("Camel Case: ")
# defining a main function
def main():

# printing snakecase and the line not ends
    print(f"Snake Case: ", end="")

# inside main()  defining a function
    camel_to_snake()

 
def camel_to_snake():
# for loop to get all the char of the input name 
    for n in name:


# Using str func to find the capital letter 
        if n.isupper():
          
# printing '_' before the capital letter
          print("_" + n.lower(),end="")

        else:
             
# if there is no capital letter lowercasing and printing
             print(n.lower(), end="")
           
 
# Calling the main func   
main()



        
