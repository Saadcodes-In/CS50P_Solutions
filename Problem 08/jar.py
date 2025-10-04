
class Jar:
    def __init__(self, capacity=12):
        if not int(capacity) or capacity < 0:
            raise ValueError("Capacity should be a non negative integer")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return self._size * "🍪"

    def deposit(self, n):
        if self._size + n > self.capacity:
            raise ValueError("Too many, Cookies")
        self._size += n

    def withdraw(self, n):
        if self._size < n:
            raise ValueError("Not Enough Cookies")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size


jar = Jar(80)
jar.deposit(50)
jar.withdraw(10)
print(jar)
