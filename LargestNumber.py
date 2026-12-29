def Maximum():
    No1=int(input("Enter first number: "))
    No2=int(input("Enter second number: "))
    No3=int(input("Enter third number: "))

    if No1>No2 and No1>No3:
        result=No1
    elif No2>No1 and No2>No3:
        result=No2
    else:
        result=No3

    print("Largest number is:", result)


def main():
    Maximum()

if __name__=="__main__":
    main()