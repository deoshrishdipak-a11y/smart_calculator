
while True:
    print("welcome")
    print("""
    select the type 
    1.complex- type c
    2.normal- type n
    """)
    choice = input()
    print("""
    select the operation
    1.additon: type ad
    2.subtraction: type sub
    3.multiplication: type mul
    4.division: type div
    """)
    op = input()
    if choice == "n":
        print("enter the numbers:")
        num1 = int(input())
        num2 = int(input())
    elif choice == "c":
        print("""
        enter the numbers in the format give below
        r1+i1j
        r2+i2J
        """)
        r1 = float(input("enter the real part of first no. :"))
        i1 = float(input("enter the imaginary part of first no. :"))
        r2 = float(input("enter the real part of second no.:"))
        i2 = float(input("enter the imaginary part of second no. :"))
        num1 = complex(r1, i1)
        num2 = complex(r2, i2)
    else:
        print("invalid choice")
        continue
    if op == "ad":
        print("addition is :", num1+num2)
    elif op == "sub":
        print("subtraction is:", num1-num2)
    elif op == "mul":
        print("multiplication is:", num1*num2)
    elif op == "div":
        if num2 != 0:
            print("division is:", num1/num2)
        else:
            print("invalid input")
    else:
        print("invalid selection")
    choose = input("do you want to continue yes or no :").upper()
    if choose == "NO":
        print("stopping...")
        break
