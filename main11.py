import tkinter as tk

window = tk.Tk()
window.geometry('600x800')
window.config(background='dodgerblue4')

label = tk.Label(window, text='AI CLUB', background='dodgerblue4', foreground='ivory1', font=('Arial', 30, 'bold'))
label.pack(pady=20)

label1 = tk.Label(window, text='Анкета участника', background='dodgerblue4', foreground='ivory1', font=('Arial', 13))
label1.pack()

label2 = tk.Label(window, text='Ваше имя', background='dodgerblue4', foreground='ivory1', font=('Arial', 15, 'bold'))
label2.pack(pady=20)

nm = tk.Entry(window, width=50)
nm.pack()

label3 = tk.Label(window, text='Ваш возраст', background='dodgerblue4', foreground='ivory1', font=('Arial', 15, 'bold'))
label3.pack(pady=20)

ag = tk.Entry(window, width=50)
ag.pack()

label4 = tk.Label(window, text='Интересующая область ИИ', background='dodgerblue4', foreground='ivory1', font=('Arial', 15, 'bold'))
label4.pack(pady=20)

inter = tk.Entry(window, width=50)
inter.pack()

aa = tk.Label(window, text='Заполните анкету и нажмите клопку', background='royalblue4', foreground='steelblue', font=('Arial', 10, 'bold'), pady=7)
aa.pack(pady=15)

def click():
    print('Анкета отправлена')
    button_label.config()

button_label = tk.Label()
button_label.pack()


button = tk.Button(window, text='Отправить анкету', command=click)
button.pack()



window.mainloop()