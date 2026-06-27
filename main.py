from tkinter import *
KM_CONVERTION_RATE=1.609

def on_click():
    miles_value=float(input_miles.get())
    km_value=miles_value * KM_CONVERTION_RATE
    km_label.config(text=f"{km_value}")


window=Tk()
window.minsize(width=300, height=100)
window.config(pady=100,padx=50)

#label
is_equal_to=Label(text="is equal to: ")
is_equal_to.grid(column=0,row=1)

#entry
input_miles=Entry()
input_miles.grid(column=1,row=0)

#label
km_label=Label(text="0")
km_label.grid(column=1,row=1)

#button
calculate=Button(text="Calculate",command=on_click)
calculate.grid(column=1,row=2)

#label
miles=Label(text="Miles")
miles.grid(column=2,row=0)

#label
km=Label(text="Km")
km.grid(column=2,row=1)

window.mainloop()