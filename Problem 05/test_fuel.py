from fuel import convert, gauge

def main():
    test_convert_gauge()
    test_gauge_convert()

def test_convert_gauge():
    assert convert("1/2") == 50
    assert gauge(1) == "E"

def test_gauge_convert():
    assert convert("1/4") == 25
    assert gauge(99) == "F"

if __name__ == "__main__":
    main()
    

