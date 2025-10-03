import sys
import os


if len(sys.argv) != 2:

    print(f'Usage:{sys.argv[0]} input_file')
    sys.exit(1)

print(f'Opening file {sys.argv[1]}')

if not os.path.exists(sys.argv[1]):
        print('File does not exist.')
        sys.exit(1)

f = open(sys.argv[1], 'r')

print('Reading two integers.')
num1 = int(f.readline())
num2 = int(f.readline())



print(f'Closing file {sys.argv[1]}')
f.close()


print(f'\nnum1: {num1}')


print (f'num2: {num2}')

print(f'num1 + num2: {num1 + num2}')
