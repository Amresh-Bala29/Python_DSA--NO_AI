#Lambada functions --> in-line functions

#simple lambda functoin
square = lambda x: x**2

#multiple arguments
mult_nums = lambda x,y,z: x*y*z

#recursive lambda function
factorial = lambda x: 1 if x == 0 else x * factorial(x-1)

#lambda function that calls another function
factorial_mult = lambda x,y: factorial(x) * factorial(y)

#test
print(square(2))
print(mult_nums(2,3,4))
print(factorial(6))
print(factorial_mult(3,4))