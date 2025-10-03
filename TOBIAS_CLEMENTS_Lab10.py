# Create a tkinter application that includes an Entry Widget and a Text Widget. Bind key press events for the Entry widget as follows:
# 	- If a non-alphanumeric key is pressed (Shift, Caps Lock etc.), insert the 	message ‘It is a non-alphanumeric key’ into the Text Widget.
# 	- If a lowercase letter is pressed (between ‘a’ and ‘z’), insert the message 	‘It is a lowercase letter.’ into the Text Widget.
# 	- If an uppercase letter is pressed (between ‘A’ and ‘Z’), insert the 	message  ‘It is an uppercase letter.’ into the Text Widget.
# 	- If a number is pressed (between ‘0’ and ‘9’), insert the message
# 	‘It is a number.’ into the Text Widget.
# Note:
# An alphanumeric character is a character that is either a letter (A-Z, a-z) or a digit (0-9).
# Hints:
# For non-alphanumeric keys, len(event.keysym) > 1

import tkinter as tk
# defines a function called Key_pressed with the attribute event
def Key_pressed(event):
# key is  equal to to the attribued key that is pressed
    key = event.keysym
# if the key is a alphabetical letter run the next line
    if key.isalpha():
# if the key is a lowercased letter run the next line
        if key.islower():
# inserts the following text into the widget if the key is considered a lowercased letter
            text_widget.insert("end", "It is a lowercase letter.\n")
        else:
# inserts the following text into the widget if the key is considered a uppercased letter
            text_widget.insert("end", "It is an uppercase letter.\n")
# else-if the key is the
    elif key.isdigit():
# inserts the the text into the widget if the key pressed is
        text_widget.insert("end", "It is a number.\n")
    else:
        text_widget.insert("end", "It is a non-alphanumeric key.\n")

# Create the main window
root = tk.Tk()
root.title("Key Press Events")

# Create Entry Widget
entry_widget = tk.Entry(root)
entry_widget.pack()

# Create Text Widget
text_widget = tk.Text(root)
text_widget.pack()

# Bind key press event to the Entry Widget
entry_widget.bind("<Key>", Key_pressed)

# Used to start the main loop
root.mainloop()











