def main():
    time = input("What time is it:")
    time_in_hours = convert(time)

    if 7<=time_in_hours<=8:
        print("Breakfast Time")
    elif 12<=time_in_hours<=13:
        print("Lunch Time")
    elif 17<=time_in_hours<=18:
        print("Dinner Time")

    



def convert(time):
    hours , minutes = time.split(":")
    hours = int(hours)
    minutes = int(minutes)
    return hours + minutes/60


if __name__ == "__main__":
    main()