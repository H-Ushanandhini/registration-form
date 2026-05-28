from tkinter import ttk
from tkinter import messagebox
import tkinter as tk
root=tk.Tk()
root.title('Register form')
root.geometry('1200x900')
root.configure(bg='#ecf0f1')
#Header
header=tk.Frame(root,height=60)
header.pack(fill='x',padx=5,pady=5)
header.pack_propagate(False)

h_label=tk.Label(header, text='Registration From',font=('Robbin',16,'bold'),fg='white',bg='#1e3a5f')
h_label.pack(fill='x')
h_label.pack(pady=10)
#Content
content=tk.Frame(root, bg='white',padx=30)
content.pack(fill='x',pady=40,expand=True,padx=20)
#Name
name_label=tk.Label(content, text='Enter your Name',font=('Arial',13,'bold'),bg='white',fg='black')
name_label.pack(pady=5)

name_entry=tk.Entry(content, font=('Arial',13),width=30)
name_entry.pack(pady=5)
name_entry.focus()
#Age
age_label=tk.Label(content, text='Enter your Age',font=('Arial',13,'bold'),bg='white',fg='black')
age_label.pack(pady=5)

age_entry=tk.Entry(content, font=('Arial',13),width=30)
age_entry.pack(pady=5)
age_entry.focus()
#Gender
gender=tk.StringVar(value='Selecet Gender')

gender_label=tk.Label(content, text='Select Gender',font=('Arial',13,'bold'),bg='white',fg='black')
gender_label.pack(pady=5)

gender_frame=tk.Frame(content,bg='white',)
gender_frame.pack(padx=40,pady=5)

tk.Radiobutton(gender_frame, text='Male',variable=gender,value='Male',font=('Arial',11)).pack(side='left',padx=10)
tk.Radiobutton(gender_frame, text='Female',variable=gender,value='Female',font=('Arial',11)).pack(side='left',padx=10)
tk.Radiobutton(gender_frame, text='Other',variable=gender,value='Other',font=('Arial',11)).pack(side='left',padx=10)
#Email
email_label=tk.Label(content, text='Enter your Email',font=('Arial',13,'bold'),bg='white',fg='black')
email_label.pack(pady=5)

email_entry=tk.Entry(content, font=('Arial',13),width=30)
email_entry.pack(pady=5)
email_entry.focus()
#Phone
ph_label=tk.Label(content, text='Enter your Phone',font=('Arial',13,'bold'),bg='white',fg='black')
ph_label.pack(pady=5)

ph_entry=tk.Entry(content, font=('Arial',13),width=30)
ph_entry.pack(pady=5)
ph_entry.focus()
#City
d_label=tk.Label(content,text='Select City', font=('Arial',13,'bold'),bg='white',fg='black')
d_label.pack(padx=20,pady=(20))
cities=['Hyderabad','Chennai','Mumbai','Delhi','Bengalore','Pune']
dropdown=ttk.Combobox(content,values=cities,font=('Arial',12))
dropdown.set('Select City')
dropdown.pack(pady=5,padx=20)
#Result label
result_label=tk.Label(content,text='',font=('Arial',13),fg='green',bg='white')
result_label.pack(pady=10)

#Submit funcion
def submit():
    name=name_entry.get().strip()
    age=age_entry.get().strip()
    gender_selected=gender.get().strip()
    email=email_entry.get().strip()
    phone=ph_entry.get().strip()
    city=dropdown.get().strip()
    if not name:
        messagebox.showwarning('Oops!','Please enter your name!')
        name_entry.delete(0,tk.END)
        name_entry.focus()
        return
    
    if not age:      
        messagebox.showwarning('Oops!','Please enter your age!')
        age_entry.delete(0,tk.END)
        age_entry.focus()
        return
    try:
        age_num=int(age)
        if age_num<18 or age_num>120:
            messagebox.showwarning('Oops!','Age must between 18-120!')
            age_entry.delete(0,tk.END)
            return
    except:
        result_label.configure(text=' Age must be a numeric!',fg='#e74c3c')
        return
    if not gender_selected:
        messagebox.showwarning('Oops!','Please select your gender')
        gender_selected.delete(0,tk.END)
        gender_selected.focus()
        
    if not email:
        messagebox.showwarning('Oops!','Please enter your email!')
        email_entry.delete(0,tk.END)
        email_entry.focus()
        return
   
    if not phone:
        messagebox.showwarning('Oops!','Please enter your Phone Number!')
        ph_entry.delete(0,tk.END)
        ph_entry.focus()
        return
    if len(phone)!=10:
        messagebox.showwarning('Oops!','Phone number must be 10 digits!')
        ph_entry.delete(0,tk.END)
        return
    if not phone.isdigit():
        messagebox.showwarning('Oops!','Phone must contain only numbers')
        ph_entry.delete(0,tk.END)
        ph_entry.focus()
        return
        
    if city=='Select City':
        messagebox.showwarning('Oops!','Please select you city!')
        dropdown.set('Select City')
        dropdown.focus()
        return
    result_label.config(text=f'Successfully Registered!!, {name}',fg= 'green',font=('Arial',15,'bold'))
#Clear function
def clear():
    name_entry.delete(0,tk.END)
    name_entry.focus()
    age_entry.delete(0,tk.END)
    age_entry.focus()
    gender.set('Select Gender')
    email_entry.delete(0,tk.END)
    email_entry.focus()
    ph_entry.delete(0,tk.END)
    ph_entry.focus()
    dropdown.delete(0,tk.END)
    dropdown.focus()
    
#Button 
b1_frame=tk.Frame(content, bg='white')
b1_frame.pack(pady=10)
    
submit=tk.Button(b1_frame, text='Submit',command=submit,font=('Robbin',12,'bold'),bg='#1e3a5f',fg='white',width=15,relief='flat',cursor='hand2')
submit.pack(side='left',padx=5)

clear=tk.Button(b1_frame, text='Clear', command=clear, font=('Robbin',12,'bold'), bg='#1e3a5f', fg='white', width=15, relief='flat', cursor='hand2')
clear.pack(side='left',padx=5)
root.mainloop()
                                                  
                 
