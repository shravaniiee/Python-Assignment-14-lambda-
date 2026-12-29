CheckEven=lambda No:No%2==0

def main():
    No=int(input("Enter a number: "))

    result=CheckEven(No)
    print(result)


if __name__=="__main__":
    main()