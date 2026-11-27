from tkinter import*
from tkinter.ttk import*

screen = Tk()

screen.title("Multiplication Tabel")
screen.geometry("400x500")

maths_label = Label(screen,text="Mathematical Table")
maths_label.place(x=100,y=10)

num_label = Label(screen,text="Number and Range: ")
num_label.place(x=50,y=40)

num = IntVar()
combo_box = Combobox(screen,textvariable=num,width=10)
combo_box["values"] = list(range(0,101))
combo_box.place(x=200,y=40)

radiobutton_num = IntVar()
num_10 = Radiobutton(screen,text="10",variable=radiobutton_num,value=10)
num_20 = Radiobutton(screen,text="20",variable=radiobutton_num,value=20)
num_30 = Radiobutton(screen,text="30",variable=radiobutton_num,value=30)
num_10.place(x=300,y=40)
num_20.place(x=300,y=60)
num_30.place(x=300,y=80)
radiobutton_num.set(10)

def multiplying():
    result = ""
    number = num.get()
    number2 = radiobutton_num.get()
    for i in range(number2+1):
        result += str(number) + "x" + str(i) + "=" + str(number*i) + "\n"
    result_label = Label(screen,text=result)
    result_label.place(x=200,y=140)

gen_button = Button(screen,text="Generate",command=multiplying)
gen_button.place(x=200,y=100)

mainloop()