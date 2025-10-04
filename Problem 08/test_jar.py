from jar import Jar



def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0 

    jar2 = Jar(5)
    assert jar2.capacity == 5 
    

    



    


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3


    


def test_withdraw():
    jar = Jar(10)
    jar.deposit(6)
    jar.withdraw(5)
    assert jar.size == 1
    