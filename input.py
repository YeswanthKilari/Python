#input file it returns the value in string format

# name = input("Enter your name : ")
# age = int(input("Enter your age : "))

# print(type(age))

# age = age + 1

# # print(f"hello {name} welcome to the python world");
# print(f"Your age is : {age} and your name is : {name}")

#exercise 1
#find the area of a rectangle 
#formule is area = length * width

length_of_rectangle = float(input("Enter the length of rectangle : "));
widht_of_rectangle = float(input("Enter the width of rectangle : "));

area_of_rectangle = length_of_rectangle * widht_of_rectangle;

print(f"The area of rectangle is : {area_of_rectangle}");


#exercise 2
#shopping cart program

item = input("Enter the item you want to buy : ");
price = float(input(f"Enter the price of {item} : "));
quantity = int(input(f"Enter the quantity of {item} : "));

_price = price * quantity;

print(f"The total price of {quantity} {item} is : ${_price:.2f}");
