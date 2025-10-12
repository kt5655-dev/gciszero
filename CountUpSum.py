def count_up(num):
    
    sum = 0
    count = 0
    while count<=num:
        print(count)
        sum = sum + count 
        count += 1
    print(sum)
        
        
n = int(input("enter your number:"))
count_up(n)