Cube = lambda No: No * No * No

def main():
    No = int(input("Enter a number: "))
    result = Cube(No)
    print("Cube of the number is:", result)


if __name__=="__main__":
    main()