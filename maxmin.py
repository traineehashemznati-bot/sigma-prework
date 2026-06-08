def maxmin(numbers):
    highest = numbers[0]
    lowest = numbers[0]

    for num in numbers:
        if num > highest:
            highest = num
        elif num < lowest:
            lowest = num

    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")


numbers = [3, 1, 8, 6, 4, 5, 2, 9]
maxmin(numbers)
