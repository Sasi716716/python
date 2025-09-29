# class sasi:
#     print("this is a class")
#     def display(sasi):
#        a=10
#        b=20
#        print(a+b)

# obj=sasi()
# obj.display()

# class mobile:
#     def __init__(self,Brand,Battery,Ram,Camera,Price):
#         self.Brand=Brand
#         self.Battery=Battery
#         self.Ram=Ram
#         self.Camera=Camera
#         self.Price=Price
#     def display(self):
#         print("Brand:",self.Brand)
#         print("Battery:",self.Battery)
#         print("Ram:",self.Ram)
#         print("Camera:",self.Camera)
#         print("Price:",self.Price)
    
# obj=mobile('VIVO','4900mah','8GB','64MP',21000)

# obj.display()

class sasi:
    def __init__(self,Brand,Battery,Ram,Camera,Price):
        self.Brand=Brand
        self.Battery=Battery
        self.Ram=Ram
        self.Camera=Camera
        self.Price=Price
    def display(self):
        print("Mobile Details")
        print("Brand:",self.Brand)
        print("Battery:",self.Battery)
        print("Ram:",self.Ram)
        print("Camera:",self.Camera)
        print("Price:",self.Price)
obj=sasi('VIVO','4900MAH','8GB','64MP',21000)
obj.display()