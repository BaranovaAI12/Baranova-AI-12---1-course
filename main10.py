import tkinter as tk

window = tk.Tk()
window.title('07.12.2026')
window.geometry('400x300')
window.config(background='light blue')

def click():
    print('ааааа')
    button_label.config(text='ааааа')

def uc():
    button_label.config(text='ггггг')

label = tk.Label(window, text='Баранова Дарья ИИ 12', background='sandy brown', foreground='white', font=('Arial', 13, 'bold'), padx=20, pady=20)
label.pack(pady=20)


button_label = tk.Label(window, text='ггггг')
button_label.pack()

button = tk.Button(window, text='                  ', command=click)
button.pack()

button2 = tk.Button(window, text='                  ', command=uc)
button2.pack()

window.mainloop()
