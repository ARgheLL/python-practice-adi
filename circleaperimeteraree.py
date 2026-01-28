import math
print("---------------------Lets find area and perimetr of circlee --------------------------")
radius=float(input("define the radius of circle :"))
area=(math.pi*pow(radius,2))                                                         #pow(variable,the power u uwanna take it power)
peremeter=(2*math.pi*radius)                                           
print(f"area of circle is: {round(area,2)}")                                        #round(variable,nuber of digits to be rounded)
print(f"peremeter of circle is : {round(peremeter,2)}")
print("-----------------program end--------------------")