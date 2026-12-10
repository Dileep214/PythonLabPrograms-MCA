1. #SumOfSquares

def sumOfSquares(numbers):
    total = 0
    for num in numbers:
        total += (num**2)
    return total
list1 = [2,3,4,5]
print("Sum of Squares:  ",sumOfSquares(list1))


2. # Function with Default Arguments

def argumentFunctions(name, course="MCA"):
    print("name: ",name)
    print("course: ",course)
argumentFunctions("Dileep")


