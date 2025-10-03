import csv

def create_file():
    try:
        file_name = input("Enter file name: ")
        with open(file_name, 'w') as file:
            print(f"File {file_name} created successfully.")
    except Exception as error:
        print("An error occurred during the CREATE operation!")
        print(f"Error details: str{error}")

def read_text_file():
    try:
        file_name = input('Name of text file: ')
        with open(file_name, 'r') as file:
            file_contents = file.read()
            print("File contents:")
            print(file_contents)
    except FileNotFoundError:
        print(f"File '{file_name}' not found.")
    except Exception as e:
        print("An error occurred during the Read operation!")
        print (f"Error details: {str(e)}")

def append_text_file():
    try:
        file_name = input("Enter the file name: ")
        text_append = input("Enter the text to be added: ")
        with open(file_name, 'a') as file:
            file.write(text_append)
            print("Text appended successfully")
    except FileNotFoundError:
        print("File not found. An error occurred during the APPEND operation!")
    except Exception as error:
        print(f"An error has occurred during the APPEND operation: {error}")

def search_text_file():
    try:
        file_name = input("Search file name: ")
        text_search = input("Text to search for: ")
        with open(file_name, 'r') as file:
            content = file.read()
            index = content.find(text_search)
            if index != -1:
                print(f"Text found at index: {index}")
            else:
                print("No results")
    except Exception as error:
        print("An error occurred during the FIND operation:", error)
        print(f"An error occurred during the search operation: {error}")

def export_to_csv():
    try:
        file_name = input("Enter the name of the text file to export data from: ")
        csv_file_name = input("Name of CSV file: ")
        with open(file_name, 'r') as text_file, open(csv_file_name, 'w', newline='') as csv_file:
            reader = csv.reader(text_file)
            writer = csv.writer(csv_file)
            for row in reader:
                writer.writerow(row)
            print("Data exported to CSV successfully.")
    except Exception as error:
        print("Error occurred during Export operation:", error)

while True:
    print("--- --- --- Main Menu --- --- ---")
    print("Choose option:")
    print("[1] Create new text file\n[2] Read text file content\n[3] Append to text file")
    print("[4] Search text file\n[5] Export to CSV\n[6] Exit program")

    option = input("option: ")

    if option == '1':
        create_file()
    elif option == '2':
        read_text_file()
    elif option == '3':
        append_text_file()
    elif option == '4':
        search_text_file()
    elif option == '5':
        export_to_csv()
    elif option == '6':
        print("Exiting the program.")
        break
    else:
        print("Invalid option. Please choose a valid option (1-6).")












































# from tkinter import (Tk, Text,BOTH)
#
#
# def record(event):
#     print('Key = {}'.format(event.keysym))
#
#
#
# root = Tk()
#
#
#
# text = Text(root, width = 20, height = 5
#
# text.bind("<KeyPress>", record)
#
#
# text.pack(expand= True, fill = BOTH)
# root.mainloop()

#---------------------------------------------

