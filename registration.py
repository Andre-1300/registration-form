import tkinter as tk

root = tk.Tk()
root.title('registration form')
root.geometry('600x400')
root.config(bg='green')

title = tk.Label(root, text = 'Form', font = ('Courier New', 25), fg='white', bg='green')
title.place(x=250, y=20)

label_n = tk.Label(root, text = 'Name', font = ('Georgia', 13), fg='white', bg='green')
label_n.place(x=10, y=70)

name = tk.Entry(root, width=50)
name.place(x=130, y=73)

label_c = tk.Label(root, text = 'Course', font = ('Georgia', 13), fg='white', bg='green')
label_c.place(x=10, y=100)

course = tk.Entry(root, width=50)
course.place(x=130, y=103)

label_s = tk.Label(root, text = 'Semester', font = ('Georgia', 13), fg='white', bg='green')
label_s.place(x=10, y=130)

semester = tk.Entry(root, width=50)
semester.place(x=130, y=133)

label_fn = tk.Label(root, text = 'Form No.', font = ('Georgia', 13), fg='white', bg='green')
label_fn.place(x=10, y=160)

form = tk.Entry(root, width=50)
form.place(x=130, y=163)

label_cn = tk.Label(root, text = 'Contact No.', font = ('Georgia', 13), fg='white', bg='green')
label_cn.place(x=10, y=190)

contact = tk.Entry(root, width=50)
contact.place(x=130, y=193)

label_e = tk.Label(root, text = 'Email id', font = ('Georgia', 13), fg='white', bg='green')
label_e.place(x=10, y=220)

email = tk.Entry(root, width=50)
email.place(x=130, y=223)

label_a = tk.Label(root, text = 'Address', font = ('Georgia', 13), fg='white', bg='green')
label_a.place(x=10, y=250)

address = tk.Entry(root, width=50)
address.place(x=130, y=253)

button = tk.Button(root, text='Submit', font=('Verdana', 16, 'bold'), fg='white', bg='red', padx=5, pady=5)
button.place(x=230, y=290)

root.mainloop()