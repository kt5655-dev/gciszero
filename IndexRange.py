def func1():
    index = 0
    a_range = range(10,-1,-1)
    length = len(a_range)
    while index < length:
         each_number = a_range[index]
         print(each_number, end=" ")
         index += 1
        
func1()

def func2():
    a_range = range(10,-1,-1)
    for num in a_range:
        print(num, end=" ")
        
func2()