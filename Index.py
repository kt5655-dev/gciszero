def printchar(name):
    print (name)
    index = -1
    while index >= -len (name):
        print(name[index])
        index -= 1
        
n = input("enter your name:")
printchar(n)