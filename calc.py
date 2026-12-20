from tkinter import *
import tkinter.messagebox


#========================= setting =============================
root = Tk()
root.geometry('400x200')
root.title('calculator')
root.resizable(width=False, height=False)
color = 'gray'
root.configure(bg=color)

#========================== frame ==============================

top_first = Frame(root, width=400, height=50, bg=color)
top_first.pack(side=TOP)

top_second = Frame(root, width=400, height=50, bg=color)
top_second.pack(side=TOP)

top_third = Frame(root, width=400, height=50, bg=color)
top_third.pack(side=TOP)

top_forth = Frame(root, width=400, height=50, bg=color)
top_forth.pack(side=TOP)

#========================== variables ===============================

num1 = StringVar()
num2 = StringVar()
res_value = StringVar()

#============================ functions =============================

def errorMsg(ms):
    if ms == 'error':
        tkinter.messagebox.showerror('Error' , 'Something went wrong.')
    elif ms == 'Division error.':
        tkinter.messagebox.showerror('Division error', 'Can not divide by 0.')





def plus():
    try:
        value = float(num1.get()) + float(num2.get())
        res_value.set(value)
    except:
        errorMsg('error')

def minus():
    try:
        value = float(num1.get()) - float(num2.get())
        res_value.set(value)
    except:
        errorMsg('error') 

def mul():
    try:
        value = float(num1.get()) * float(num2.get())
        res_value.set(value)
    except:
        errorMsg('error')   

def div():
    if num2.get() == '0':
        errorMsg('Division error.')
    elif num2.get() != '0':
        try:
           value = float(num1.get()) / float(num2.get())
           res_value.set(value)
        except:
           errorMsg('error')                              


#============================ button ================================

btn_plus = Button(top_third, text="+" ,width = 10, highlightbackground = color, command=lambda:plus())
btn_plus.pack(side = LEFT ,  padx = 10, pady= 10)

btn_minus = Button(top_third, text="-" ,width = 10, highlightbackground = color, command=lambda:minus() )
btn_minus.pack(side = LEFT ,  padx = 10, pady= 10)

btn_mul = Button(top_third, text="*" ,width = 10, highlightbackground = color, command=lambda:mul())
btn_mul.pack(side = LEFT ,  padx = 10, pady= 10)

btn_div = Button(top_third, text="/" ,width = 10, highlightbackground = color, command=lambda:div())
btn_div.pack(side = LEFT ,  padx = 10, pady= 10)

#=========================== entries and labels ==========================

label_first_num = Label(top_first, text='Input number 1:', bg=color)
label_first_num.pack(side= LEFT, padx=10, pady=10)
first_num = Entry(top_first, highlightbackground=color, textvariable=num1) 
first_num.pack(side=LEFT)

label_sec_num = Label(top_second, text='Input number 2:', bg=color)
label_sec_num.pack(side= LEFT, padx=10, pady=10)
sec_num = Entry(top_second, highlightbackground=color, textvariable=num2) 
sec_num.pack(side=LEFT)

res = Label(top_forth, text='Result:', bg=color)
res.pack(side=LEFT, padx=10, pady=10)

res_num = Entry(top_forth, highlightbackground= color, textvariable=res_value)
res_num.pack(side=LEFT)




root.mainloop()