Divisible = lambda No:No%5==0


def main():
    No=int(input("Enter a number: "))

    result=Divisible(No)
    print(result)


if __name__=="__main__":
    main()