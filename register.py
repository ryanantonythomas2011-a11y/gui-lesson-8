from tkinter import*
from tkinter.ttk import*

screen = Tk()

screen.title("Student Registration")
screen.geometry("550x450")

title_label = Label(screen,text="Coding Class Registration",font=("Arial",20,"bold"))
title_label.place(x=85,y=20)

course_label = Label(screen,text="Select Your Course:",font=("Arial",12))
course_label.place(x=190,y=90)

course = StringVar()

combo_box = Combobox(screen,textvariable=course,width=30)
combo_box["values"] = ["Game Development","Python Programming","Web Development","App Development"]
combo_box.current(0)
combo_box.place(x=140,y=125)

batch_label = Label(screen,text="Select Batch Timing:",font=("Arial",12))
batch_label.place(x=185,y=180)

batch = StringVar()

morning = Radiobutton(screen,text="Morning (10 AM)",variable=batch,value="Morning")
evening = Radiobutton(screen,text="Evening (5 PM)",variable=batch,value="Evening")

morning.place(x=85,y=230)
evening.place(x=300,y=230)

batch.set("Morning")

def enrolling():
    selected_course = course.get()
    selected_batch = batch.get()

    result_label.config(text="Registered for " + selected_course + " in the " + selected_batch + " Batch")

result_label = Label(screen,text="",font=("Arial",12,"bold"),foreground="green")
result_label.place(x=0,y=380)

enroll_button = Button(screen,text="Enroll Now",command=enrolling)
enroll_button.place(x=220,y=290)

mainloop()