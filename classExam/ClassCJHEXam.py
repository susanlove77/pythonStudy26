# result = 0
# def add(num):
#     global result
#     result = result +num
#     return result
# print(add(3))
# print(add(4))
#
# result1= 0
# result2= 0
#
# def add(num):
#     global result1
#     result1 = result1+num
#     return result1
#
# def add2(num):
#     global result2
#     result2 = result2+num
#     return result2
#
# print(add(3))
# print(add(4))
# print(add2(3))
# print(add2(7))
#
# class Calculator:
#
#     def __init__(self):
#         self.result = 0
#     def add(self,num):
#         self.result += num
#         return self.result
# cal1=Calculator()
# cal2=Calculator()
#
# print(cal1.add(3))
# print(cal1.add(4))
# print(cal2.add(4))
# print(cal2.add(5))

# class FourCal:
#     pass
# a = FourCal()
# print(type(a))
#
# a.setdata(4,2)
#
# class FourCal:
#     def setdata(self,first,second):
#         self.first = first
#         self.second = second
# # FourCal end
# a = FourCal()
# a.setdata(4,2)
# print(a.first)
# print(a.second)
# class FourCal:
#      def setdata(self,first,second):
#         self.first = first
#         self.second = second
#
#         self.first = 4
#         self.second = 2
# a= FourCal()
# a.setdata(4,2)
# print(a.first)
# print(a.second)
#
# class FourCal:
#     def setdata(self, first, second):
#         self.first = first
#         self.second = second
#         self.first=4
#         self.second =2
#
# a= FourCal()
# a.setdata(4,2)
# print(a.first)
# print(a.second)

# a= FourCal()
# b= FourCal()
#
# a.setdata(4,2)
# print(a.first)
# b.setdata(3,7)
# print(b.first)

# class FourCal:
#     def setdata(self,first,second):
#         self.first = first
#         self.second = second
#     def add(self):
#         result = self.first + self.second
#         return result
# a = FourCal()
# a.setdata(4,2)
# print(a.add())

# class FourCal:
#     def setdata(self,first,second):
#         self.first = first
#         self.second = second
#
#     def add(self):
#         result = self.first + self.second
#         return result
#     def sub(self):
#         result = self.first- self.second
#         return result
#     def mul(self):
#         result = self.first * self.second
#         return result
#     def div(self):
#         result = self.first / self.second
#         return result
# a=FourCal()
# b=FourCal()
# a.setdata(4,2)
# b.setdata(3,8)
# print(a.add())
# print(a.sub())
# print(a.mul())
# print(a.div())
# print(b.add())
# print(b.sub())
# print(b.mul())
# print(b.div())

class FourCal:
    def __init__(self,first,second):
        self.first = first
        self.second = second
    def setdata(self,first,second):
        self.first = first
        self.second = second
    def add(self):
        result = self.first + self.second
        return result
    def sub(self):
        result = self.first - self.second
        return result
    def mul(self):
        result = self.first * self.second
        return result
    def div(self):
        result = self.first / self.second
        return result
a= FourCal(4,2)
print(a.add())
print(a.div())
print(a.sub())
print(a.mul())

class MoreFourCal(FourCal):
    def pow(self):
        result = self.first ** self.second
        return result
a = MoreFourCal(4,2)
print(a.pow())
print(a.add())


class MoreFourCal(FourCal):
    def div(self):
        if self.second ==0:
            return 0
        else:
            return self.first/self.second
a=MoreFourCal(4,0)
print(a.div())

class Family:
    lastname = "김"
Family.lastname = "박"
a=Family()
b=Family()
c=Family()
a.lastname ="최"
print(a.lastname)
print(b.lastname)
print(c.lastname)

















