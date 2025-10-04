from twttr import shorten 

def main():
    test_shorten()

def test_shorten():
    assert shorten("Twitter") == "Twttr"
    assert shorten("how are you") == "hw r y"
    
if __name__ == "__main__":
    main()




