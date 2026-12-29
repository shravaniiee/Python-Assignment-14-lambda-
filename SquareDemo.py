Square =lambda No: No * No


def main():
    No = int(input("Enter a number: "))
    result = Square(No)
    print("Square of the number is:", result)


if __name__=="__main__":
    main()