number = int(input("Enter number: "))

digits = 0

# counting digits using while loop
while number != 0:
    digits = digits + 1
    number = number // 10

print("The total digits is", digits)