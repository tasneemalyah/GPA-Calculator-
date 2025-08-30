from tkinter import *

root = Tk()
root.geometry("400x200")
root.title("GPA Calculator")


def Subject():

    l = Label(text="Enter the cridit hours")
    l.pack(side=TOP)

    inputtxt = Text(root, height=1, width=5)
    inputtxt.pack(side=TOP)

    l2 = Label(text="Enter your mark")
    l2.pack(side=TOP)

    inputmark = Text(root, height=1, width=5)
    inputmark.pack(side=TOP)

    # option_list = ["A", "A-", "B+", "B", "B-",
    #                "C+", "C", "C-", "D+", "D", "D-", "F"]

    # value_inside = StringVar(root)
    # value_inside.set("Select your grade letter")

    # menu = OptionMenu(root, value_inside, *option_list)
    # menu.pack(side=TOP)


# def CalculateGPA(event):
#     ch=0
#     pv=0
#     qp=0
#     tqp=0
#     tch=0
#     gpa=0

#     if value_inside.get == "A":
#         pv = 4
#     elif value_inside.get == "A-":
#         pv = 3.67
#     elif value_inside.get == "B+":
#         pv = 3.33
#     elif value_inside.get == "B-":
#         pv = 3
#     elif value_inside.get == "C+":
#         pv = 2.67
#     elif value_inside.get == "C":
#         pv = 2.33
#     elif value_inside.get == "C-":
#         pv = 2
#     elif value_inside.get == "D+":
#         pv = 1.67
#     elif value_inside.get == "D":
#         pv = 1.33
#     elif value_inside.get == "D-":
#         pv = 1
#     else:
#         pv = 0
#     # ch = int(inputtxt.get())
#     # qp = ch*pv
#     # tqp += qp
#     # tch += ch
#     # gpa = DoubleVar()
#     # gpa.set(tqp / tch)
#     label.config(text=pv)
    


username = Label(root, text="Username:")
username.pack()

usernameEN = Entry(root)
usernameEN.pack()

password = Label(root, text="Password:")
password.pack()

passwordEN = Entry(root, show="*")
passwordEN.pack()

mybutton = Button(root, text="Add another subject", command=Subject)
mybutton.pack()


l = Label(text="Enter the cridit hours")
l.pack(side=TOP)

inputtxt = Text(root, height=1, width=5)
inputtxt.pack(side=TOP)


l = Label(text="Enter the cridit hours")
l.pack(side=TOP)

inputtxt = Text(root, height=1, width=5)
inputtxt.pack(side=TOP)

l2 = Label(text="Enter your mark")
l2.pack(side=TOP)

inputmark = Text(root, height=1, width=5)
inputmark.pack(side=TOP)


# option_list = ["A", "A-", "B+", "B", "B-",
#                "C+", "C", "C-", "D+", "D", "D-", "F"]

# value_inside = StringVar(root)
# value_inside.set("Select your grade letter")

# menu = OptionMenu(root, value_inside, *option_list)
# menu.pack(side=TOP)

mygpa = Button(root, text="Calculate my GPA")
# mygpa.bind("<Button-1>", CalculateGPA)
mygpa.pack()

label = Label(root, text="your GPA =")
label.pack()

l.pack()
# menu.pack()
inputtxt.pack()

mainloop()
