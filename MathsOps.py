def print_prompt(a,b):
  #a = int(input("enter your first number:"))
  #b = int(input("enter your second number:"))
  print("your numbers are",a,"and",b)
  
  print(a+b)
  print(a*b)
  print(a-b)
  print(a//b)

def master():
 a = int(input("enter your first number:"))
 b = int(input("enter your second number:"))
 print_prompt(a,b)

master()