class abc:
  def __init__(self,a):
    self.a = a
  def __it__(self,other):
    if(self.a<other.a):
      return "obj1<obj2"
    else:
      return "obj2< obj1"
obj1 = abc(2)
obj2 = abc(3)
print(obj1.a,obj2.a)

