import csv

def read_csv(filename):
    with open(filename) as f:
        next(f)
        r=csv.reader(f)
        for row in r:
            print(row)
read_csv('demo.csv')