import tkinter as tk
def press(key):
    global expression
    expression += str(key)
    equation.set(expression)
    entry.icursor(tk.END)
def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("Error")
        expression = ""
def clear():
    global expression
    expression = ""
    equation.set("")
def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)
root = tk.Tk()
root.title("Calculator")
root.geometry("350x480")
root.config(bg="#1e1e1e")
root.resizable(False, False)
expression = ""
equation = tk.StringVar()
entry = tk.Entry(
    root,
    textvariable=equation,
    font=("Segoe UI", 26, "bold"),
    bg="grey",
    fg="white",
    bd=10,
    relief="flat",
    justify="right",
    width=16
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=15)
btn_style = {
    "width": 6,
    "height": 2,
    "font": ("Segoe UI", 14),
    "bg": "white",
    "fg": "black",
    "activebackground": "#444"
}
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]
for (text, row, col) in buttons:
    if text == "=":
        tk.Button(
            root,
            text=text,
            command=equalpress,
            bg="#ff9500",
            fg="white",
            font=("Segoe UI", 14, "bold"),
            width=6,
            height=2
        ).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(
            root,
            text=text,
            command=lambda t=text: press(t),
            **btn_style
        ).grid(row=row, column=col, padx=5, pady=5)
tk.Button(
    root,
    text="C",
    command=clear,
    bg="#ff3b3b",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=13,
    height=2
).grid(row=5, column=0, columnspan=2, pady=10)
tk.Button(
    root,
    text="⌫",
    command=backspace,
    bg="#555",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=13,
    height=2
).grid(row=5, column=2, columnspan=2, pady=10)
root.mainloop()




