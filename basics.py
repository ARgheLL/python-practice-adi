#string
x='apple'
print(f"i like {x}")
# integer
y= 22
print(f"i am {y}")
# float
price=2.33
print(f"i have {price} money")
# boolean
student= True
print(f"are u a student: {student}")
#typecasting
name="Aditya"
age = 21
gpa = 3.2
student=True
gpa=int(gpa)
age=float(age)
student=str(student)
print(age,student,gpa)
#input
name=input("what is ur name :")
print(f"ur name is {name}")
age=input("how o.d are u")    #input is consider as string
age=int(age)                  #   or u can go like  int(input())
age+=1
print(f"u are {age}")
# math
import math
print(math.pi)
print(math.e)
x=9.9
result=math.sqrt(x)
result2=math.ceil(x)
result3=math.floor(x)
#something new pow nad round
radius=2
area=(math.pi*pow(radius,2))                                                         #pow(variable,the power u uwanna take it power)
peremeter=(2*math.pi*radius)                                           
print(f"area of circle is: {round(area,2)}")                                        #round(variable,nuber of digits to be rounded)
# square root
a= float(input("enter a"))
b= float(input("enter b"))
c=math.sqrt(pow(a,2)+pow(b,2))                        # math.sqrt(int,float)
#format specifires
num1=1.2344453
print(f"the nume u enter is {num1:.2f}")    # .2f will make the float 2 decimal
print(f"the num u put {num1:>10}")         # make them space of 10 and arrows make it alignment
print(f"the num u put {num1:<10}")
print(f"the num u put {num1: }")
print(f"the num u put {num1:+,.2f}")      # , will add , after 100 place and you can put more than one after the:
# while loop
num=1
while num<=100:
    print(num)
    ++num
#for loop

for x in range (1,10):
    print(x)
for x in reversed(range(1,11)):
    print(x)
# end feature
for x in range(1,10):
    print(x,end=" yea ")
# list set tuples
fruits=["apple","orange","bannana","orange"]
print(fruits[1])  #u can acess element by [] and print a range[first::end] 
# or go like for loop   for x in range fruits: print(x)
fruits.insert(10,"kakakak")
print(fruits)
