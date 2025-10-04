

def main():
    print(validate(input("Enter IPV4 Address:")))


def validate(ip):
    try:
        one, two, three, four = ip.split(".", 4)
        int_one = int(one)
        int_two = int(two)
        int_three = int(three)
        int_four = int(four)
        if 0 <= int_one <= 255 and 0 <= int_two <= 255 and 0 <= int_three <= 255 and 0 <= int_four <= 255:
            return True
        else:
            return False
    except:
        return False


if __name__ == "__main__":
    main()
