for row in range(5):
         s = ""
         for col in range(5):
              if row == 0 or row == 4 or col == 0 or col == 4:
                    s = s + "*"
              else:
                   s  = s + "$"
         print(s)
