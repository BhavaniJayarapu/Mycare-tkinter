import tkinter
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import datetime
from PIL import Image, ImageTk

window=Tk()
window.title("BookMyCare")
logo_img = Image.open("logo.jpg").resize((100, 100))
logo = ImageTk.PhotoImage(logo_img)
label=Label(window,image=logo)
label.grid(row=1,column=2)

def submit():
    global c4, c5, c6
    messagebox.showinfo(title="patient details", message=f"Name:={el.get()}\nAge:={e2.get()}\nGender:={val.get()}\nMobile:={e4.get()}\nCity:={e5.get()}\nHospital name:={e2.get()}\nHealth issue:={e5.get()}\nSpecialist:={c3.get()}")
    doctor_label=Label(window,text="Doctor name:")
    doctor_label.grid(row=9,column=1)
    date_label=Label(window,text=("Date:-"))
    date_label.grid(row=10,column=1)
    time_label=Label(window,text="Select slot:-")
    c4=ttk.Combobox(window,width=10,values=["Dr.Deepak Namjoshi(MBBS)","Dr.M.Sudhir(MBBS)","Dr.William W.Grosh(Oncologist)","Dr.Shivani(Dentist)","Dr.George A.Beller(Cardiologist)"])
    c4.grid(row=9,column=2)
    c5=ttk.Combobox(window,width=10,values=[date for date in range(1,32)])
    c5.grid(row=10,column=2)
    c6=ttk.Combobox(window,width=10,values=["09:00AM-10:00AM","10:00AM-11:00AM","11:00AM-12:00PM","12:00PM-01:00PM","01:00PM-02:00PM","02:00PM-03:00PM","02:00PM-04:00PM","03:00PM-04:00PM"])
    c6.grid(row=11,column=2)
    c6.grid(row=11,column=2)


def book():
    messagebox.showinfo(title="appointment booked!",message=f"Appointment Details: \n\n Doctor:={c4.get()}\n {e5.get()} in August-2024\n Slot:={c6.get()}")

B1 = Button(window, text="Book appointment", command=book)
B1.grid(row=10, column=2)
name_label=Label(window,text="Name:=")
age_label=Label(window,text="Age:=")
gender_label=Label(window,text="Gender:=")
mobile_label=Label(window,text="Mobile:=")
city_label=Label(window,text="City:=")
hospname_label=Label(window,text="Hospital:=")
health_label=Label(window,text="Health issue:=")
specialist_label=Label (window, text="Specialist:-")
el=Entry (window)
e2=Entry (window)
val=StringVar()
r1=Radiobutton (window, text="Male", variable=val, value="Male")
r2=Radiobutton (window, text="Female", variable=val, value="Female")
e4=Entry (window)
e5=Entry (window)
c2=ttk.Combobox (window, width=10, values=["MALLA REDDY HEALTH CITY", "YASHODA", "APOLLO", "KIMS", "NIMS", "GANDHI", "CARE"])
c1=ttk.Combobox (window, width=10, values=["ERRAGADDA ", "HITECH-CITY", "GACHIBOWLI", "BANJARAHILLS", "JUBLEEHILLS"])
c3=ttk.Combobox (window, width=10, values=["DENTIST", "OPTHALMOLOGIST", "CARDIOLOGIST" "DERMATOLOGIST", "NEUROLOGIST", "PEDIATRICIAN", "ORTHOPEDICIAN"])
empty_label = Label(window)
empty_label.grid(row=0, column=0)
name_label.grid(row=2,column=1,pady=(0,5))
age_label.grid(row=3,column=1,pady=(0,5))
gender_label.grid(row=4,column=1)
mobile_label.grid(row=5,column=1)
city_label.grid(row=6,column=1)
hospname_label.grid(row=7,column=1)
health_label.grid(row=8,column=1)
specialist_label.grid(row=9,column=1) 
el.grid(row=2,column=2,pady=(0,5))
e2.grid(row=3,column=2,pady=(0,5))
r1.grid(row=4, column=2,pady=5)
r2.grid(row=4, column=3, pady=5)
e4.grid(row=5,column=2, pady=5)
e5.grid(row=8,column=2,pady=5)
c1.grid(row=6,column=2,pady=5)
c2.grid(row=7,column=2, pady=5)
c3.grid(row=9,column=2,pady=5)
window.mainloop()