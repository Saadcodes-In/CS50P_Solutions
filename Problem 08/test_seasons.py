from seasons import age_in_minutes
from seasons import age_in_words


def main():
    test_birth_age()
    test_two_year_before_date()


def test_birth_age():
    assert age_in_words(age_in_minutes(
        1991-1-1)) == "Five hundred twenty-five thousand, six hundred minutes"


def test_two_year_before_date():
    assert age_in_words(age_in_minutes(
        2023-9-2)) == "one million fifty-three thousand seventeen minutes"
