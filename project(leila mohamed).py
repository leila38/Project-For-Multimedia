import tkinter as tk

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Calculator")
root.config(bg="#ffd6e7")  

entry = tk.Entry(root, width=22, font=("Arial", 20), bd=5, justify="right", bg="#fff0f7")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

button_bg = "#ffb3d9"   
button_bg2 = "#d4a5ff"  

buttons = [
    ("7", button_bg), ("8", button_bg), ("9", button_bg), ("/", button_bg2),
    ("4", button_bg), ("5", button_bg), ("6", button_bg), ("*", button_bg2),
    ("1", button_bg), ("2", button_bg), ("3", button_bg), ("-", button_bg2),
    ("0", button_bg), (".", button_bg), ("=", "#ff66b3"), ("+", button_bg2),
]

row = 1
col = 0

for (text, color) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2, bg=color, fg="white",
                        font=("Arial", 16, "bold"),
                        command=calculate)
    else:
        btn = tk.Button(root, text=text, width=5, height=2, bg=color, fg="black",
                        font=("Arial", 16),
                        command=lambda val=text: click(val) if val not in ["+", "-", "*", "/"] else click(val))

    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

clear_btn = tk.Button(root, text="C", width=22, bg="#ff80bf", fg="white",
                      font=("Arial", 16, "bold"), command=clear)
clear_btn.grid(row=row, column=0, columnspan=4, pady=10)

root.mainloop()
