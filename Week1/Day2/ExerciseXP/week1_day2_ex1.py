print("Hello World\n"*4)


print ((99**3)*8)


5 < 3 # False
3 == 3 # True
3 == "3" # False
#"3" > 3 # TypeError
"Hello" == "hello" # False



computer_brand = "Asus"
print(f"I have a {computer_brand} computer")


#Create a variable called name, and set it’s value to your name.
name = "Omer"
#Create a variable called age, and set it’s value to your age.
age = 35
#Create a variable called shoe_size, and set it’s value to your shoe size.
shoe_size = 47
#Create a variable called info and set it’s value to an interesting sentence about yourself. The sentence must contain all the variables created in parts 1, 2, and 3.
info = f"My name is {name}, I am {age} years old and my shoe size is {shoe_size}."
print(info)


a = 13
b = 8
if a > b:
    print("Hello World")


input_number = int(input("Hello, please enter a number: "))
if input_number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")


input_name = str(input("Hello, what is your name?"))
if input_name == "Omer" or input_name == "omer" or input_name =="OMER":
	print("Probably you have the best name in the world")

else:
    print("That's a cool name also")



user_height = int(input("Please put your height in centimeters"))

if user_height > 145:
	print("You are tall enough to ride")
else:
 print("It's not enough, make youself taller and come back")