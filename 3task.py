class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def move(self,dx,dy):
        self.x=self.x+dx
        self.y=self.y+dy
    def __str__(self):
        return "Point("+str(self.x)+", "+str(self.y)+")"
class Line:
    def __init__(self,p1,p2):
        self.p1=p1
        self.p2=p2
    def length(self):
        a=self.p2.x-self.p1.x
        b=self.p2.y-self.p1.y
        return (a**2+b**2)**0.5
    def move(self,dx,dy):
        self.p1.move(dx,dy)
        self.p2.move(dx,dy)
    def __str__(self):
        return "Line("+str(self.p1)+", "+str(self.p2)+")"
start = Point(0, 0)
end = Point(3, 4)
line = Line(start, end)
print(line)
print(line.length())
line.move(1, 1)
print(start)
print(line.length())
