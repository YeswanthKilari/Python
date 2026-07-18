
#strings

first_name = "Kilari"
last_name = "yeswanth"

print(type(first_name))
print(first_name + " " + last_name);


#integers

age = 21
print("Your age is :" + str(age));
#another way to print age
print(f"Your age is : {age}");

#floats

price = 99.99
print(f"The price is : ${price:.2f}");
print("The price is : $" + str(price)); #easy way to print float values
print("Your gpa is : "+ str(8.5))

#boolean

is_student = True
print(f"Are you a student? : {is_student}");

if is_student:
    print("you are a student of this college");
else:
    print("you are not a student of this college");






