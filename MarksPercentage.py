def marks(perc):
    if pc > 90:
        print ("your grade is A")
    elif 90>pc>75:
        print ("your grade is B")
    elif 75>pc>60:
        print ("your grade is C")
    elif pc<60:
        print ("fail")
    else:
        print ("invalid grade")
        
pc = float(input("enter your percentage:" ))
marks(pc)