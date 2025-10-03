
from tkinter import Tk, Button, Label, Entry, Text, END, NORMAL, DISABLED, font
from tkinter.messagebox import showinfo
from datetime import datetime
import sqlite3
import csv
conn = sqlite3.connect('student_records.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS students (pantherid INTEGER
PRIMARY KEY, name TEXT, email TEXT)''')
conn.commit()
app = Tk()
app.title('Student Records')
app.geometry('1000x700')
# custom font
custom_font = font.nametofont("TkDefaultFont") # Start with the default font
custom_font.configure(size=18) # Set the desired font size
# Set the custom font as the default font
app.option_add("*Font", custom_font)
# Create Entry Fields
pid_label = Label(app, text='PantherID')
pid_label.grid(row=0, column=0, columnspan = 2)
pid_entry = Entry(app)
pid_entry.grid(row=0, column=1, columnspan = 2)
name_label = Label(app, text='Name')
name_label.grid(row=1, column=0, columnspan = 2)
name_entry = Entry(app)
name_entry.grid(row=1, column=1, columnspan = 2)
email_label = Label(app, text='Email')
email_label.grid(row=2, column=0, columnspan = 2)
email_entry = Entry(app)
email_entry.grid(row=2, column=1, columnspan = 2)

# Create Buttons


# Create Textbox for Displaying Records
record_display = Text(app)
record_display.grid(row=5, column=1, columnspan=2)


add_button = Button(app, text='Add Student')
add_button.grid(row=3, column=0, columnspan=2)

def add_student():
    pantherid = pid_entry.get()
    name = name_entry.get()
    email = email_entry.get()
    cursor.execute('INSERT INTO students (pantherid, name, email) VALUES (?, ?, ?)',
(pantherid, name, email))
    conn.commit()
    showinfo(message='Student record added.')
    pid_entry.delete(0,END)
    name_entry.delete(0,END)
    email_entry.delete(0,END)

list_button = Button(app, text='List Students')
list_button.grid(row=4, column=0, columnspan=2)

def list_students():
    cursor.execute('SELECT * FROM students')
    records = cursor.fetchall()
    record_display.config(state=NORMAL)
    record_display.delete(1.0, END)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    record_display.insert(END, f'Student List as of {timestamp}\n')
    for record in records:
        record_display.insert(END, f"PantherID: {record[0]}\nName: {record[1]}\nEmail:{record[2]}\n\n")


    # Define functions for the new features
search_button = Button(app, text='Search Record')
search_button.grid(row=3, column=1, columnspan=2)
def search_student():
    pantherid = pid_entry.get()
    if not pantherid:
        showinfo("Search Record", "Please enter a PantherID to search for a record")
        return

    cursor.execute('SELECT * FROM students WHERE pantherid = ?', (pantherid,))
    record = cursor.fetchone()

    if record:
        record_display.config(state=NORMAL)
        record_display.delete(1.0, END)
        record_display.insert(END, f"PantherID: {record[0]}\nName: {record[1]}\nEmail: {record[2]}\n")
    else:
        showinfo("Search Record", f"No record was found for {pantherid}")


update_button = Button(app, text='Update Record')
update_button.grid(row=3, column=2, columnspan=2)

def update_student():
    pantherid = pid_entry.get()
    name = name_entry.get()
    email = email_entry.get()

    if not pantherid or not name or not email:
        showinfo("Update Record", "Please enter PantherID, Name, and Email to update a record.")
        return

    cursor.execute('SELECT * FROM students WHERE pantherid = ?', (pantherid,))
    record = cursor.fetchone()

    if record:
        cursor.execute('UPDATE students SET name = ?, email = ? WHERE pantherid = ?', (name, email, pantherid))
        conn.commit()
        showinfo("Update Record", "Record updated successfully.")
    else:
        showinfo("Update Record", f"No record was found for PantherID {pantherid}")


delete_button = Button(app, text='Delete Record')
delete_button.grid(row=4, column=1, columnspan=2)

def delete_student():
    pantherid = pid_entry.get()

    if not pantherid:
        showinfo("Delete Record", "Please enter a PantherID to delete a record.")
        return

    cursor.execute('SELECT * FROM students WHERE pantherid = ?', (pantherid,))
    record = cursor.fetchone()

    if record:
        cursor.execute('DELETE FROM students WHERE pantherid = ?', (pantherid,))
        conn.commit()
        showinfo("Delete Record", "Record deleted successfully.")
        pid_entry.delete(0, END)
        name_entry.delete(0, END)
        email_entry.delete(0, END)
    else:
        showinfo("Delete Record", f"No record was found for PantherID {pantherid}")
export_csv_button = Button(app, text='Export to CSV')
export_csv_button.grid(row=4, column=2, columnspan=2)

def export_to_csv():
    cursor.execute('SELECT * FROM students')
    records = cursor.fetchall()

    if records:
        with open('students.csv', 'w', newline='') as csv_file:
            csv_writer = csv.writer(csv_file)
            csv_writer.writerow(['PantherID', 'Name', 'Email'])
            csv_writer.writerows(records)
        showinfo("Export to CSV", "Records exported to students.csv")
    else:
        showinfo("Export to CSV", "No records to export.")




    # Configure the new buttons with their respective functions
add_button.config(command=add_student)
(list_button.config(command=list_students))
search_button.config(command=search_student)
update_button.config(command=update_student)
delete_button.config(command=delete_student)
export_csv_button.config(command=export_to_csv)

# Start the Tkinter main loop
app.mainloop()