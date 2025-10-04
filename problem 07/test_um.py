from um import count
def main():
    test_um_count()
    test_no_um()
    test_multiple_um()

def test_um_count():
    assert count("um, please, help me") == 1 


def test_no_um():
    assert count("Yummy") == 0

def test_multiple_um():
    assert count("UM, um , um.., how are you") == 3

