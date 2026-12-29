Min = lambda No1, No2: No1 if No1 < No2 else No2


def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    if No1 < No2:
        result = No1
    else:
        result = No2

    print("Minimum number is:", Min(No1, No2))


if __name__=="__main__":
    main()