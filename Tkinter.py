# Components - 1, Label 2. Entry. Entry3. button
from tkinter import Tk, Label, Entry,Button

root = Tk()

txt = Text(master=root, width=20, height=5)

txt.pack()

root.mainloop()
#Entry-----------------------------

def onKeyPressed(event):
    print(f"You have Pressed: {event.keysym}")


text = Text(root)

text.bind("KeyPress", onKeyPressed)
text.pack()





entry = Entry(master=root)
entry.grid(row=0, column=1)

#Button_______________
button = Button(master=root, text= 'Check speed:', command=on())
button.grid(row=1, column=1)
#-------------------------------
root.option_add("*Font",custom_font)



# Event handler
def onCheckSpeedButtonClicked():
    global entry
    global txt
    speed = int(entry.get())
    if speed<40:
        txt.insert(END, 'Driving too slow...\n')
    elif speed>70:
        showinfo(message= 'Driving too fast....')
        


speed = int(entry.get())





if speed<40:
    print('Driving too slow....')
elif speed>70:
    print('Driving too fast....')
else:
    print('Your speed ')



#-------------------------------




#--------------------------------------------------
from tkinter import Tk, Text, BOTH

def record(event):
    print('Key={}'.format(eve))
#Component 4 -TExt
txt = Text(master=root,height=3, width=20 )
txt.grid(row=2, column=1, )