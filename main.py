# create customer class


# PLL PART
from CMS_BLL import *
from tkinter import *
from tkinter import messagebox


def bAdd_Click():
    cust = Customer()


    cust.id = vId.get()
    cust.name = vName.get()
    cust.age = vAge.get()
    cust.gender = vGender.get()
    cust.contact = vContact.get()
    cust.email = vEmail.get()
    cust.add_customer()
    cust.sortbyId()
    messagebox.showinfo("CMS", "Customer Added Successfully")
    vId.set("")
    vName.set("")
    vAge.set("")
    vGender.set("")
    vContact.set("")
    vEmail.set("")


def bSearch_Click():
    cust = Customer()


    cust.id = vId.get()
    cust.search_customer()
    vName.set(cust.name)
    vAge.set(cust.age)
    vGender.set(cust.gender)
    vContact.set(cust.contact)
    vEmail.set(cust.email)


def bModify_Click():
    cust = Customer()


    cust.id = vId.get()
    cust.name = vName.get()
    cust.age = vAge.get()
    cust.gender = vGender.get()
    cust.contact = vContact.get()
    cust.email = vEmail.get()
    cust.modify_customer()
    messagebox.showinfo("CMS", "Customer Modified Successfully")
    vId.set("")
    vName.set("")
    vAge.set("")
    vGender.set("")
    vContact.set("")
    vEmail.set("")


def bDelete_Click():
    cust = Customer()


    cust.id = vId.get()
    cust.delete_customer()
    messagebox.showinfo("CMS", "Customer Deleted Successfully")
    vId.set("")
    vName.set("")
    vAge.set("")
    vGender.set("")
    vContact.set("")
    vEmail.set("")


def bShowAll_Click():
    rootcustomer = Tk()


    lblIdHead = Label(rootcustomer, text="Id", font=20, bg="blue", width=15)
    lblIdHead.grid(row=0, column=0)
    lblNameHead = Label(rootcustomer, text="Name", font=20, bg="blue", width=
    15)
    lblNameHead.grid(row=0, column=1)
    lblAgeHead = Label(rootcustomer, text="Age", font=20, bg="blue", width=15)
    lblAgeHead.grid(row=0, column=2)
    lblGenderHead = Label(rootcustomer, text="Gender", font=20, bg="blue",
                          width=15)
    lblGenderHead.grid(row=0, column=3)
    lblContactHead = Label(rootcustomer, text="Contact", font=20, bg="blue",
                           width=15)
    lblContactHead.grid(row=0, column=4)
    lblEmailHead = Label(rootcustomer, text="Email", font=20, bg="blue", width=
    15)
    lblEmailHead.grid(row=0, column=5)
    row = 0
    for e in Customer.cust_list:
        row += 1
    for i in range(5):
        lblcustId = Label(rootcustomer, text=f"{e.id}", font=20, width=15, bg=
        "gray")
    lblcustId.grid(row=row, column=0)
    lblcustName = Label(rootcustomer, text=f"{e.name}", font=20, width=15,
                        bg="gray")
    lblcustName.grid(row=row, column=1)
    lblcustAge = Label(rootcustomer, text=f"{e.age}", font=20, width=15, bg
    ="gray")
    lblcustAge.grid(row=row, column=2)
    lblcustGender = Label(rootcustomer, text=f"{e.gender}", font=20, width=
    15, bg="gray")
    lblcustGender.grid(row=row, column=3)
    lblcustContact = Label(rootcustomer, text=f"{e.contact}", font=20, width=
    15, bg="gray")
    lblcustContact.grid(row=row, column=4)
    lblcustEmail = Label(rootcustomer, text=f"{e.email}", font=20, width=15,
                         bg="gray")
    lblcustEmail.grid(row=row, column=5)


def bdump_click():
    cust = Customer()


    cust.savetopickle()


def bload_click():
    cust = Customer()


    cust.loadfromPickle()


def bExit_Click():
    root.destroy()


root = Tk()
root.geometry("600x500+500+200")
root.title("First GUI")
# menubar = Menu(root, background="blue", fg = "white")
l1 = Label(root, text="Enter customer Id:", font=20, padx=4)
l1.grid(row=0, column=0)
vId = StringVar()
eId = Entry(root, textvariable=vId, font=20, )
eId.grid(row=0, column=1)
l2 = Label(root, text="Enter customer Name:", font=20)
l2.grid(row=1, column=0)
vName = StringVar()
eName = Entry(root, textvariable=vName, font=20)
eName.grid(row=1, column=1)
l3 = Label(root, text="Enter customer Age:", font=20)
l3.grid(row=2, column=0)
vAge = StringVar()
eAge = Entry(root, textvariable=vAge, font=20)
eAge.grid(row=2, column=1)
l4 = Label(root, text="Enter customer Gender:", font=20)
l4.grid(row=3, column=0)
vGender = StringVar()
eGender = Entry(root, textvariable=vGender, font=20)
eGender.grid(row=3, column=1)
l5 = Label(root, text="Enter customer Contact:", font=20)
l5.grid(row=4, column=0)
vContact = StringVar()
eContact = Entry(root, textvariable=vContact, font=20)
eContact.grid(row=4, column=1)
l6 = Label(root, text="Enter customer Email:", font=20)
l6.grid(row=5, column=0)
vEmail = StringVar()
eEmail = Entry(root, textvariable=vEmail, font=20)
eEmail.grid(row=5, column=1)
b1 = Button(root, text="ADD", font=10, width=10, height=1, command=
bAdd_Click)
b1.grid(row=6, column=0)
b2 = Button(root, text="Search", font=10, width=10, height=1, command=
bSearch_Click)
b2.grid(row=6, column=1)
b3 = Button(root, text="Modify", font=10, width=10, height=1, command=
bModify_Click)
b3.grid(row=6, column=2)
b4 = Button(root, text="Delete", font=10, width=10, height=1, command=
bDelete_Click)
b4.grid(row=7, column=0)
b6 = Button(root, text="Show all", font=10, width=10, height=1, command=
bShowAll_Click)
b6.grid(row=7, column=1)
b7 = Button(root, text="DUMP", font=10, width=10, height=1, command=
bdump_click)
b7.grid(row=7, column=2)
b8 = Button(root, text="LOAD", font=10, width=10, height=1, command=
bload_click)
b8.grid(row=8, column=0)
b9 = Button(root, text="Exit", font=10, width=10, height=1, command=
bExit_Click)
b9.grid(row=8, column=1)
root.mainloop()