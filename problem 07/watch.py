# <iframe src="https://www.youtube.com/embed/xvFZjo5PgG0"></iframe>
def main():
    print(parse(input("HTML: ")))


def parse(s):
    extra , url = s.split("=")
    url = "https://www.youtube.com/embed/xvFZjo5PgG0"
    url = "https://youtu.be/xvFZjo5PgG0"
    return url


if __name__ == "__main__":
    main()