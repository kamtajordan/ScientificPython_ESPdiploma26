class Complexnumber:
    def __init__(self, re, im):
        self.re = re
        self.im = im

    def __add__(self, z):
        return Complexnumber(self.re + z.re, self.im + z.im)

    def __sub__(self, z):
        return Complexnumber(self.re - z.re, self.im - z.im)

    def __mul__(self, z):
        return Complexnumber(self.re*z.re - self.im*z.im, self.re*z.im + self.im*z.re)

    def __truediv__(self, z):
        return Complexnumber((self.re*z.re + self.im*z.im)/(z.re**2 + z.im**2), (self.im*z.re - self.re*z.im)/(z.re**2 + z.im**2))
    def __str__(self):
        return str(self.re) + " + " + str(self.im) + "i"
    
if __name__ == "__main__":
    x = Complexnumber(5, 2)
    y = Complexnumber(10, 19)
    print("x: ", x)
    print("y: ", y)
    print("x + y: ", x + y)
    print("x - y: ", x - y)
    print("x * y: ", x * y)
    print("x / y: ", x / y)
