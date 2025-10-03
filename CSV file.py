import csv

with open('grades.csv', 'r') as csvfile:
    grades_reader = csv.reader(csvfile, delimimter=',')

    row_num = 1
    for row in grades_reader:
        print(f'Row #{row_num}: {row}')
        row_num += 1

# 12.1 Reading files
# 12.2 Writing files
# 12.3 Interacting with file systems
# 12.4 Binary Data
# 12.5 Command line arguments and files
# 12.6 The with statement
# 12.7 Comma-separated values
