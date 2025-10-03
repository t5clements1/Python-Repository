# Steps for files
infile = open("C:\\Users\\Tobias Clements\\PycharmProjects\\pythonProject6\\Algorithims_Debugging", 'r')
# step-2: Perform read/writes
print(infile.read(30))
# step-3: Close
infile.close()
# return the file




# Steps for files
infile = open("C:\\Users\\Tobias Clements\\PycharmProjects\\pythonProject6\\Algorithims_Debugging", 'r')
# step-2: Perform writes
infile.write()
# return the file




 def numWords(filename):
# 'returns the number of word infile filename'
    infile = open(filename)
#     content = infile.read()
#     infile.close()
#     wordList = content.split()
#     return len(wordList)
#
# def numLines(filename):
# #'returns the number of lines in file filename'
#
# lineList = infile.readlines()
# infile.close() =
# return len(lineList)



# Byte function is used to to represent a single of byte values
data1 = bytes(3)
data2 = bytes([12, 22, 20, 1])
print(data1)
print(data2)


# Inspecting the binary contents of a image
f = open('guitar.jpg', 'rb')
contents = f.read()
print("bytes read:", len(content),'bytes')
print('Contents:')
print(contents)
f.close()







