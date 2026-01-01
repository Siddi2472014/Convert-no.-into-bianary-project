#Coverting the number inputted by the user into bianary numbers using nested loops
num = float(input("Enter a decimal number: "))
if num < 0 or not num.is_integer():
    print("Please enter a non-negative integer.")
else:
    num = int(num)
    if num == 0:
        print("Binary: 0")
    else:
        binary = ""
        while num > 0:
            remainder = num % 2
            binary = str(remainder) + binary
            num = num // 2
        print(f"The Binary number is: {binary}")