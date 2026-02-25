import tkinter as tk
import os
from tkinter import filedialog, messagebox, colorchooser, font
def change_color():
    color=colorchooser.askcolor(title='Select color for text')
    text_area.config(fg=color[1])
def change_font(*args):
    text_area.config(font=(font_name.get(), font_size.get()))
def new():
    window.title('Untitled')
    text_area.delete(0.0, 'end')
def open_file():
    file_path=filedialog.askopenfilename(defaultextension='.txt',
                        filetypes=(('All files', '*.*'),), initialdir='PracticeFiles')
    try:
        window.title(os.path.basename(file_path))
        text_area.delete(0.0, 'end')
        with open(file_path) as file:
            text_area.insert(0.0, file.read())
    except Exception as e:
        print(f'Unable to read file: {e}')
def save():
    file_path=filedialog.asksaveasfilename(title='Save As', initialdir='PracticeFiles',
        defaultextension='.txt', filetypes=(('Text Files', '*.txt'), ('All Files', '*.*')))
    if file_path is None:
        return
    else:
        try:
            window.title(os.path.basename(file_path))
            with open(file_path, 'w') as file:
                file.write(text_area.get(0.0, 'end'))
        except Exception as e:
            print(f'Unable to save file: {e}')
def cut():
    text_area.event_generate('<<Cut>>')
def copy():
    text_area.event_generate('<<Copy>>')
def paste():
    text_area.event_generate('<<Paste>>')
def about():
    messagebox.showinfo(title='About', message='This is your own code')
window=tk.Tk()
window.title('Text Editor')
window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=0)
window.grid_columnconfigure(0, weight=1)
window_width=window_height=500
screen_width=window.winfo_screenwidth()
screen_height=window.winfo_screenheight()
x=int((screen_width/2)-(window_width/2))
y=int((screen_height/2)-(window_height/2))
window.geometry(f'{window_width}x{window_height}+{x}+{y}')
menubar=tk.Menu(window)
window.config(menu=menubar)
filemenu=tk.Menu(menubar, tearoff=0, font=('mv boli', 10))
menubar.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label='New', command=new)
filemenu.add_command(label='Open', command=open_file)
filemenu.add_command(label='Save', command=save)
filemenu.add_separator()
filemenu.add_command(label='Quit', command=quit)
editmenu=tk.Menu(menubar, tearoff=0, font=('mv boli', 10))
menubar.add_cascade(label='Edit', menu=editmenu)
editmenu.add_command(label='Cut', command=cut)
editmenu.add_command(label='Copy', command=copy)
editmenu.add_command(label='Paste', command=paste)
helpmenu=tk.Menu(menubar, tearoff=0, font=('mv boli', 10))
menubar.add_cascade(label='Help', menu=helpmenu)
helpmenu.add_command(label='About', command=about)
font_name=tk.StringVar(window)
font_name.set('arial')
font_size=tk.StringVar(window)
font_size.set('25')
text_frame=tk.Frame(window)
text_frame.grid_rowconfigure(0, weight=1)
text_frame.grid_columnconfigure(0, weight=1)
text_frame.grid(sticky='nsew')
text_area=tk.Text(text_frame, font=(font_name.get(), font_size.get()))
scroll=tk.Scrollbar(text_frame, command=text_area.yview)
text_area.grid(row=0, column=0, sticky='nsew')
scroll.grid(row=0, column=1, sticky='ns')
text_area.config(yscrollcommand=scroll.set)
frame=tk.Frame(window)
frame.grid(row=1, column=0)
color_button=tk.Button(frame, text='Color', command=change_color)
color_button.grid(row=0, column=0)
font_box=tk.OptionMenu(frame, font_name, *font.families(), command=change_font)
font_box.grid(row=0, column=1)
size_box=tk.Spinbox(frame, textvariable=font_size, from_=1, to=100,command=change_font)
size_box.grid(row=0, column=2)
window.mainloop()