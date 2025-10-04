from numb3rs import validate


def main():
    test_wrong_input()
    test_same_input()


def test_wrong_input():
    assert validate("cat") == False


def test_same_input():
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True

