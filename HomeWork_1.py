# 1. Square of a number

number = float(input("Enter a number: "))
square = number ** 2

print("Square of the number:", square)


# 2. Average of three numbers

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))
third_number = float(input("Enter third number: "))

average = (first_number + second_number + third_number) / 3

print("Average:", average)


# 3. Convert minutes to hours and minutes

total_minutes = int(input("Enter minutes: "))

hours = total_minutes // 60
minutes = total_minutes % 60

print(hours, "hours", minutes, "minutes")


# 4. Discount calculation

price = float(input("Enter price: "))
discount = float(input("Enter discount (%): "))

final_price = price - (price * discount / 100)

print("Price with discount:", final_price)


# 5. Last digit of a number

number = int(input("Enter an integer number: "))

last_digit = number % 10

print("Last digit:", last_digit)


# 6. Rectangle perimeter

length = float(input("Enter length: "))
width = float(input("Enter width: "))

perimeter = 2 * (length + width)

print("Perimeter:", perimeter)


# 7. Print digits of a 4-digit number in a column

number = int(input("Enter a 4-digit number: "))

thousands = number // 1000
hundreds = number // 100 % 10
tens = number // 10 % 10
ones = number % 10

print(thousands)
print(hundreds)
print(tens)
print(ones)