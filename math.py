#math in python 

#Normal math operation 
from math import ceil, floor
import math


friend = 5;
friend = friend + 1; #add 1 to friend
print(int(friend)) #print friend

#instead of using the above method we can use the following method to add 1 to friend
friend += 1;
print(friend) #print friend
friend -= 2;
print(friend) #print friend
friend *= 2;
print(type(friend)) #print friend
friend /= 2;
print(type(friend)) #print friend
friend += 2;
print(type(friend))


x = 3.14;
y = -4
z = 5

print(round(x))
print(ceil(x))
print(floor(x))

print(abs(y))

print(pow(z, 2)) #z to the power of 2

print(max(x, y, z)) #print the maximum value of x, y, z

print(min(x, y, z)) #print the minimum value of x, y, z

print(f"{math.pi:.2f}") #print the value of pi
print(f"{math.e:.2f}") #print the value of e

print(math.sqrt(z)) #print the square root of z

#exercise 
#find the circumference of a circle with radius 5

# radius = 10.5
# circumference = 2 * math.pi * radius
# print(f"Circumference of the circle: {circumference:.2f}")


#c = root of a^2 + b^2

a = input("Enter the value of a: ")
b = input("Enter the value of b: ")

c = math.sqrt(pow(int(a), 2) + pow(int(b), 2))
print(f"The value of c is: {c:.2f}")
