
import validators
def main():
    validate_email(input("Enter your Email address:").strip())
def validate_email(email):
    if validators.email(email):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()

    

   