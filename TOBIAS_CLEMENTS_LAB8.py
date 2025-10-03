
file_path = r"C:\Users\Tobias Clements\Downloads\exampleoutputfile.txt"

# Initialize counters
number_of_words = 0
line_number = 0
with open(file_path, 'r') as file:
    # Find number of lines
    line_count = sum(1 for line in file)
    print("Total number of lines:", line_count)
with open(file_path, 'r') as file:
    # Find number of words
    data = file.read()
    words = data.split()
    number_of_words = len(words)
    print("Total number of words:", number_of_words)
with open(file_path, 'r') as file:
    # Find number of words per line
    for line in file:
        words_in_line = len(line.split())
        print(f"line {line_number + 1}>>{words_in_line}")
        line_number += 1