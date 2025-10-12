with open("demon.txt", "r") as file:
 content = file.read()
fruits = content.strip().split()
for fruit in fruits:
 print(fruit)