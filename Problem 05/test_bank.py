from bank import value
def main():
    test_value_hello()
    test_value_h()
    test_value()

def test_value_hello():
    assert value("hello") == "$0"


def test_value_h():
    assert value("hi")== "$20"

def test_value():
    assert value("what's up") == "$100"

if __name__ == "__main__":
    main()