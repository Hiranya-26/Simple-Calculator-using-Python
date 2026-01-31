import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.configure(background="black")

equation = ""

input_field = tk.Entry(root,bg="pink",font=("arial",18),justify="right")
input_field.grid(row=0,column=0,columnspan=4,pady=10,ipady=10)

def press(number):
    global equation
    equation +=str(number)
    input_field.delete(0,tk.END)
    input_field.insert(tk.END,equation)

def clear():
    global equation
    equation = ""
    input_field.delete(0,tk.END)

def calculation():
    global equation
    try:
        answer = str(eval(equation))
        input_field.delete(0,tk.END)
        input_field.insert(tk.END, answer)
    except Exception as ex:
        input_field.delete(0,tk.END)
        input_field.insert(tk.END,"Wrong Input")
        equation=''

button_style = {
    "width": 4,
    "height": 2,
    "font": ("arial", 18),
    "bg": "black",
    "fg": "white",
    "bd": 1
}


tk.Button(root, text="1", command=lambda: press(1), **button_style).grid(row=1, column=0)
tk.Button(root, text="2", command=lambda: press(2), **button_style).grid(row=1, column=1)
tk.Button(root, text="3", command=lambda: press(3), **button_style).grid(row=1, column=2)

tk.Button(root, text="4", command=lambda: press(4), **button_style).grid(row=2, column=0)
tk.Button(root, text="5", command=lambda: press(5), **button_style).grid(row=2, column=1)
tk.Button(root, text="6", command=lambda: press(6), **button_style).grid(row=2, column=2)

tk.Button(root, text="7", command=lambda: press(7), **button_style).grid(row=3, column=0)
tk.Button(root, text="8", command=lambda: press(8), **button_style).grid(row=3, column=1)
tk.Button(root, text="9", command=lambda: press(9), **button_style).grid(row=3, column=2)

tk.Button(root, text="0", command=lambda: press(0), **button_style).grid(row=4, column=0)

tk.Button(root, text="+", command=lambda: press("+"), **button_style).grid(row=1, column=3)
tk.Button(root, text="-", command=lambda: press("-"), **button_style).grid(row=2, column=3)
tk.Button(root, text="x", command=lambda: press("*"), **button_style).grid(row=3, column=3)
tk.Button(root, text="/", command=lambda: press("/"), **button_style).grid(row=4, column=3)

tk.Button(root, text="C", command=clear, **button_style).grid(row=4, column=1)
tk.Button(root, text="=", command=calculation, **button_style).grid(row=4, column=2)


root.mainloop()