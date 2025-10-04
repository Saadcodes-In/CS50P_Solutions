plate = input("Plate: ")
def main():
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if 2<=len(plate)<=6 or plate != "," or plate != "." or plate != " ":
        return True
    
    
    


main()