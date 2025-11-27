from tkinter import*

def convert():
    con=celsius.get()
    celsius_value=float(con)
    fahrenhiet_value=celsius_value*1.8+32
    fahrenhiet.delete(0,END)
    fahrenhiet.insert(0,fahrenhiet_value)





root=Tk()
root.geometry('375x100')
root.config(bg='light blue')
celsius_label=Label(root,text='ENTER HEAT IN CELSIUS',bg='light blue',fg='black')
celsius_label.place(x=0,y=0)
fahrenheit_label=Label(root,text='FAHRENHIET',bg='light blue',fg='black')
fahrenheit_label.place(x=150,y=25)
celsius=Entry(root,width=25)
celsius.place(x=130,y=0)
fahrenhiet=Entry(root,width=20)
fahrenhiet.place(x=120,y=45)
button=Button(root,text='CONVERT',font=('Times New Roman',10,'bold'),width=10,command=convert)
button.place(x=145,y=70)

root.mainloop()