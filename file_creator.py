name = input("Enter your name: ")
color = input("Enter your favorite color: ")

with open('example.txt', 'w') as file:
    file.write(f"{name} created this file\n") 
    file.write(f"{name}'s favorite color is {color}")