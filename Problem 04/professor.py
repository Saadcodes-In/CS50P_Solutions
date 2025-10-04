import random

def main():
    
    level = get_level()
    score = 0
    generate_integer(level)
    for _ in range(10):
        X = generate_integer(level)
        Y = generate_integer(level)
        
    tries = 0
    while tries < 3:
        try:
            answer = int(input(f"{X} + {Y} = "))
            if answer == X + Y:
              score += 1
              break
            else:
                print("EEE")
                tries += 1
        except ValueError:
            print("EEE")
            tries +=1
        if tries == 3:
            print(f"{X} + {Y} = {X + Y}")
        print(f"score : {score}")



def get_level():
    while True:
        try:
            level = int(input("Level:"))
            if 1 <= level <= 3:
                return level
                
            
                
        except ValueError:
            pass
           


def generate_integer(level):
    if level == 1:
        return random.randint(0,9)
    if level == 2:
        return random.randint(10,99)
    if level == 3:
        return random.randint(100,999)
    
            


    


if __name__ == "__main__":
        main()