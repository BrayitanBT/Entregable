from tkinter import *
from tkinter import ttk

raiz=Tk()
def abrir():
    nueva=Toplevel(raiz)
    nueva.title("Esta es nueva")
    nueva.geometry("300x200")
    Label(nueva,text="HOLA").pack(pady=20)
    Button(nueva,text="REGRESAR",command=nueva.destroy).pack(pady=10)
raiz.geometry("400x300")
notebook=ttk.Notebook(raiz)
notebook.pack(expand=True,fill='both')
tab1=ttk.Frame(notebook)
tab2=ttk.Frame(notebook)
notebook.add(tab1,text="pagina 1")
notebook.add(tab2,text="pagina 2")
btn=Button(tab1,text="Abrir",command=abrir)
btn.pack(pady=50)
raiz.mainloop()