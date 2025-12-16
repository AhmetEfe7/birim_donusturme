import tkinter as tk #as yazdıktan sonra kısaltma yazılır.

#turtle: bgcolor(), setup(600,600)
#tkinter: config(bg="renk"), geometry("600x600")

def donustur():
    derece=float(metin1.get())
    fahrenheit=((derece/100)*180)+32
    metin2.insert(0,fahrenheit)


def donustur1():
    f=float(metin1.get())
    derece= (f-32)*(5/9)
    metin2.insert(0, derece)


ekran=tk.Tk()
ekran.geometry("600x600") #ekran büyüklüğü
ekran.config(bg="deepskyblue")
ekran.title("Birim Dönüştürücü")

etiket1=tk.Label(text="Dönüştürülecek Değer: ")
etiket1.pack(padx=10,pady=10)

metin1=tk.Entry(ekran) #hangi ekrana yazılacağı parantezin içine yazılır.
metin1.pack(padx=10,pady=10)

metin2=tk.Entry(ekran)
metin2.pack(padx=10,pady=10)

buton1=tk.Button(ekran,text="Dönüştür", command=lambda:donustur())
buton1.pack()
buton2=tk.Button(ekran,text="F-C Dönüştür", command=lambda:donustur1())
buton2.pack()


ekran.mainloop()
