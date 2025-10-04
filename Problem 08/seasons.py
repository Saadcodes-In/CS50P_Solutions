import datetime
import inflect
import sys
p = inflect.engine()


def main():
    try:
        Year, month, day = input("Date of Birth:").split("-")
        year_ = int(Year)
        month_ = int(month)
        day_ = int(day)
        birth_date_ = datetime.date(year_, month_, day_)
    except ValueError:
            sys.exit("Invalild Value")
    words__ = age_in_minutes(birth_date_)
    print(f"{age_in_words(words__)}minutes")
        


def age_in_minutes(birth_date):
    

    today = datetime.date.today()

    age_in_days = today - birth_date
    age_in_minutes0 = round((age_in_days.total_seconds())/60)
    return age_in_minutes0

def age_in_words(words):
    

    age_in_words = p.number_to_words(words,andword= "")

    return f"{age_in_words}minutes"

if __name__ == "__main__":
    main()
