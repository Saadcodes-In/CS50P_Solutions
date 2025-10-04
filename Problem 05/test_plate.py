from plates import is_valid

def main():
    test_plates01()
    test_plates02()
    test_plates03()
    test_plates04()

def test_plates01():
    assert is_valid("1") == False

def test_plates02():
    assert is_valid("1243433") == False

def test_plates03():
    assert is_valid("12434") == True
def test_plates04():
    assert is_valid("124.342") == False



if __name__ == "__main__":
    main()