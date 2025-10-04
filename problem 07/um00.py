
def main():
    print(count(input("Text: ")))


def count(s):
    names = s.lower().split(" ")
    um_count = 0
    for name in names:
        if "um" in name:
            um_count += 1
            total_number = um_count
        else:
            pass

    return total_number





if __name__ == "__main__":
    main()
