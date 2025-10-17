#Comparision EXO
x = 15
y = 66

if x < y:
    print("x is less than y")
elif x>y:
    print("x is greater than y")
else:
    print("x and y are equal")

c = x
x = y
y = c

#Calculator EXO

num1 = 156
num2 = 15.3

def addition(num1, num2):
    result = num1 + num2
    return result

def subtration(num1, num2):
    result = num1 - num2
    return result

def multiplication(num1, num2):
    result = num1 * num2
    return result

def division (num1, num2):
    result = num1 / num2
    return  result

Q = True

while (Q):
    print("Which of the following arithmetic expressions do you want use :\n"
    "for addition enter 1.\n" 
    "for sustraction enter 2.\n" 
    "for multiplication enter 3.\n" 
    "for division enter 4.\n" 
    "enter 5 to exit.\n")
    X = input("\nEnter a number (1 - 5) :")
    X = int(X)
    if (X ==  1):
        print(addition(num1, num2))
    elif (X == 2):
        print(subtration(num1, num2))
    elif (X == 3):
        print(multiplication(num1, num2))
    elif (X == 4):
        print(division(num1, num2))
    elif (X == 5):
        Q = False
    else:
        print("\nPlease enter a number as told.\n")

#Tempeture EXO

temp = 15 

def Fahrenheit(temp):
    Fah = temp * 1.8 + 32
    print(f"The tempeture is equal to {Fah} Fahrenheit.")
  
def Kalvin(temp):
   Kal = temp + 273.15
   print(f"The tempeture is equal to {Kal} Kalvin.")

Q = True
while Q:
  choice = input("\nEnter '1' to convert the tempeture to Fahrenheit.\nEnter '2' to convert the temperature from Celsius to Kelvin.\nEnter '3' to exit.\n")
  choice = int(choice)
  if choice == 1:
      Fahrenheit(temp)
  elif choice == 2:
      Kalvin(temp)
  elif choice == 3:
      print("The programme is closing.")
      Q = False
  else:
      choice = input("Please enter a number (1-3):")
      choice = int(choice)

#Odd or Even Number Checker EXO

number = 15

if number % 2 == 0:
    print("this number is an even number.")
else: 
    print("this number is an odd number number.")

#Password checker Exo

Password = "mohamoha123"

