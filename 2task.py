class Rectangle:
    def __init__(self,sh,d):
        if sh<=0 or d<=0:
            raise ValueError()
        self.sh=sh
        self.d=d
    def area(self):
        return self.sh*self.d
    def perimeter(self):
        return 2*(self.sh+self.d)
    def scale(self,factor):
        if factor<=0:
            raise ValueError()
        self.sh=self.sh*factor
        self.d=self.d*factor
    def __str__(self):
        return "Прямоугольник "+str(self.sh)+"×"+str(self.d)
rect = Rectangle(3, 4)
print(rect.area())
print(rect.perimeter())
rect.scale(2)
print(rect)
print(rect.area())
