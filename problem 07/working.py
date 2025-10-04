def main():
    print(convert(input("Hours: ")))


def convert(s):
    Am,Pm = s.split("to")
    Pm.replace("PM","")
    Pm0,extra = Pm.split(":")
    Pm1 = int(Pm0)


    
    if "AM" in Am:
        time01 = Am.replace("AM","")
        Am0,extra = Am.split(":")
        Am1 = int(Am0)
    
    if Pm1 < 12:
        time02 = 12 + Pm1

    return f"{time01} to {time02}:00"
        
    


if __name__ == "__main__":
    main()