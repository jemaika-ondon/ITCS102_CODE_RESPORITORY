from activity25 import taga_triangle
from activity25 import box
from activity25 import sum 
from activity25 import my_factorial

while True:
    print('M I N I  M E N U')
    print('SELECT AN OPTION')
    print('1  -  Triangle')
    print('2  -  Box')
    print('3  -  Sum')
    print('4  -  Factorial')
    print('5  -  EXIT')
    choose = int(input('Which Option To Go?:   '))

    if choose == 1:
        print('T A G A _ T R I A N G L E')
        size = int(input('Enter a size of the Triangle: '))
        taga_triangle(size)
        continue
    elif choose == 2:
        print('S I M P L E _ S U M M A T I O N')
        num1 = int(input('Enter a first number: '))
        num2 = int(input('Enter a second number: '))
        print(f'The sum of {num1} and {num2} is {sum(num1, num2)}')
        continue
    elif choose == 3:
        print('B O X')
        size = int(input('Enter a size of the box: '))
        box(size)
        continue
    elif choose == 4:
        print('F A C T O R I A L')
        num = int(input('Enter any number: '))
        print(f'The factorial of {num} is {my_factorial(num)}')
        continue
    elif choose == 5:
        print('SYSTEM EXIT')
        break
    else:
        print('INVALID CHIOSE')
        continue