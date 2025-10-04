def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if  not (2<=len(s)<=6):
    
        return False
    
    if  "," in s or  "."in s or " " in s:
        return False
    
    return True
    

if __name__ == "__main__":
    main()