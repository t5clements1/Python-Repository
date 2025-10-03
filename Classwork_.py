# GUI hello World program
from tkinter import Tk

root = Tk

root.geometry(400,400)

root.title('MyApp')

root.mainloop()
# Widget Label for displaying text
from tkinter import Tk, Label, TOP, BOTTOM, LEFT, RIGHT
root = Tk()
# Widget _ Label(class)
label = Label(master=root, text="Hello GUI World!")
            font=('Arial',24)
label.pack(side=RIGHT)
root.mainloop()
# Displaying images
from tkinter import Tk, Label, PhotoImage
root = Tk()

photo = PhotoImage(file='gsu-logo.gif')

logo= Label(master=root, image=photo, width=300, height=300)


logo.pack()
root.mainloop()
# Packing Widgets
from tkinter import Tk, Label, PhotoImage, BOTTOM, LEFT, RIGHT
root = Tk()

#trasform the GIF image to a format tkinter can display
photo1 = PhotoImage(file='gsu-logo.gif')
photo2 = PhotoImage(file='mascot.gif')
logo = Label(master=root, image=photo1, width=300, height=300)
mascot = Label(master=root, image=photo2, width=300, height=300)
text = Label(root,
font=('Helvetica', 16, 'bold italic'), foreground='white',
background='blue', padx = 25, pady = 10, text= 'Georiga State University')
text.pack(side=BOTTOM)
logo.pack(side=LEFT)
mascot.pack(side=RIGHT)
root.mainloop()
# Arranging Widgets in a Grid
from tkinter import Tk, Label, RAISED
root = Tk()
labels = ['1','2','3']
['4','5','6']
['7','8','9']
['*','0','#']

for r in range(4):
    for c in range(3):

        label = Label(root)
        relief = RAISED
        padx = 10
        text = labels[r][c]


        label.grid(row=r, column=c)

    root.mainloop()
#########################
from tkinter import Tk, Button

def clicked():
    print("Hello GUI World")

root = Tk()


button = Button(root,
        text = 'Click it', font=('Arial', 24),
        command = clicked)
button.pack()
root.mainloop()
# Once we run a new window pops up and shows the message Hello GUI world
from tkinter.messagebox import showinfo

def clicked():
    showinfo(message = 'Hello GUI world')


#
def onButtonClicked():






