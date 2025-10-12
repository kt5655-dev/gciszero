pi = 3.14

def area(r,pi):
    a = pi*r*r
    print ("area of circle is",a)

def circumference(r,pi):
    c = 2*pi*r
    print ("circumference of circle is:",c)

def main():
    r = float(input("enter your radius:"))
    area(r,pi)
    circumference(r,pi)
    

main()