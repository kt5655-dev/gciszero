def numbers():
    filenames = input("Enter filenames with spaces: ").split()
    sum = 0
    for filename in filenames:
        try:
            with open(filename, 'r') as file:
                for line in file:
                    x = line.strip()
                    try:
                        dig = float(x)
                        sum += dig
                    except ValueError:
                        print("invalid number")
        except FileNotFoundError:
            print("File not found")
    print("Total sum across all files is", total_sum)

numbers()