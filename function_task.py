#1.declare the variables
name="Evalyne"
age=19
is_AI_student=True
#2.print the output using the variables print(f"hello,my name is Evalyne.I am 19 years old and AI student status is {is_AI_student})
#question 2:control structures
#1.ask the user for a number
user_input=input("enter a number:")
number=int(user_input) #convert the text input to an integer
#2.check the conditions
if number <0:
 print("invalid input-negative numbers not allowed.")
elif number %2 ==0:
  print(f"{number}is even.")
else:
  print(f"{number} is odd")
#question 3:lists and loops
#1.create a list of 9 student names 
students = ["Monicah", "Irwine", "Benetict", "Gloria", "Faith", "Teddy", "Sandra", "Drina", "Ryan"]
#2.start the for loop 
for index, name in enumerate(students, start=1):
 print(f"{index}. {name.upper()}")
 #question 4:functions
 def area_of_circle(radius):
   pi=3.142
   return pi* (radius **2)
 #call the function to show it works
print(F"Area of circle:{area_of_circle(5)}")