from tkinter import *

root=Tk()
root.title("denomation calculator")
root.geometry("500x500")
root.config(bg="#FFFFFF")    

titl=Label(root,text="denomation calculator",font=("Courier",20),fg="#603600",bg="#FFFFFF")
titl.pack(pady=10)

lbl=Label(root,text="▽type the amount of money below ▽",font=("Courier",12),fg="#603600",bg="#FFFFFF")
lbl.pack(pady=10)

etry=Entry(root,justify="center",font=("Courier",12),fg="#FFFFFF",bg="#603600")
etry.pack(pady=10)

def dc():
    amt=int(etry.get())
    nts_1000=amt//1000
    rmdr=amt%1000
    nts_500=rmdr//500
    rmdr=rmdr%500
    nts_100=rmdr//100
    rmdr=rmdr%100
    nts_50=rmdr//50
    rmdr=rmdr%50
    nts_10=rmdr//10
    rmdr=rmdr%10
    cins=rmdr

    root2=Toplevel(root)
    root2.title("result")
    root2.geometry("300x300")
    root2.config(bg="#FFFFFF") 

    res=Label(root2,text=f"1000 notes:{nts_1000} \n 500 notes:{nts_500} \n 100 notes:{nts_100} \n 50 notes:{nts_50} \n 10 notes:{nts_10} \n 1dhs coins {cins}",font=("Courier",12),fg="#603600",bg="#FFFFFF")
    res.pack(pady=10)

    mainloop()

dcb=Button(root,text="calculat",font=("Courier",12),fg="#FFFFFF",bg="#603600",justify="center",command=dc)
dcb.pack(pady=10)

mainloop()