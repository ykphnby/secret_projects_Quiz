import tkinter
from asyncio import CancelledError
from email import message
from email.mime import image
from tkinter import font, PhotoImage, Canvas, END
from tkinter.ttk import Label, Entry, Button
from xml.dom.minidom import Text
from tkinter import messagebox
import base64

def encode(key,clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i])+ord(key_c))% 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key,enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 +ord(enc[i])-ord(key_c))%256)
        dec.append(dec_c)
    return "".join(dec)


def save_and_encrypt_notes():
    title = baslik_entry.get()
    message_box = notes_text.get("1.0", END)
    master_secret = sifre_gir_entry.get()


    if len(title) == 0 or len(message_box) == 0 or len(master_secret) == 0:
        messagebox.showwarning(title="Hata!", message="Lütfen Boş Alanları Doldurunuz!")
    else:

        message_encrypt= encode(sifre_gir_entry.get(), message_box)
        try:
            with open("myscreet.txt","a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypt}")
        except FileNotFoundError:
            with open("myscreet.txt","w") as data_file:
                data_file.write(f"\n{title}\n{message_encrypt}")

        finally:
            baslik_entry.delete(0, END)
            notes_text.delete("1.0",END)
            sifre_gir_entry.delete(0,END)
def sifre_coz():
    message_encrypt = notes_text.get("1.0",END)
    master_secret = sifre_gir_entry.get()

    if len(message_encrypt)== 0 or len(master_secret)==0:
        messagebox.showinfo(title="HATA!",message="Lüetfen Boş Alanları Doldurunuz!")
    else:
        try:
            decrypted_message = decode(sifre_gir_entry.get(),message_encrypt)
            notes_text.delete("1.0",END)
            notes_text.insert("1.0",decrypted_message)
        except:
            messagebox.showinfo(title="HATA!", message="Lütfen Şifrelenmiş Text'i Giriniz!")



window = tkinter.Tk()
window.title("Secret Notes Book")
#window.minsize(width=350,height=650)
window.config(pady=10,padx=10)
FONT = ("Verdana",12,"normal")


my_icon = PhotoImage(file="logo.png")
icon_min = my_icon.subsample(6,6)
icon_label = Label(image=icon_min)
icon_label.pack()

my_logo = PhotoImage(file="logo.png")
logo_min = my_logo.subsample(2,2)
window.iconphoto(False,logo_min)

#canvas = Canvas(height=100 , width=100)
#canvas.create_image(100,100,image=my_logo)
#canvas.pack()

baslik_label = Label(text="Lütfen Konu Başlığını Giriniz!",font=FONT)
baslik_label.pack()

baslik_entry = Entry(width=45)
baslik_entry.pack(pady=10)


notes_label = Label(text="Lütfen Kaydetmek İstediğiniz Notunuzu Giriniz!",font=FONT)
notes_label.pack()

notes_text = tkinter.Text(width=50,height=30)
notes_text.pack()

sifre_gir_label = Label(text="Lütfen Kullanmak İstediğiniz Şifrenizi Giriniz!",font=FONT)
sifre_gir_label.pack()

sifre_gir_entry = Entry(width=45)
sifre_gir_entry.pack()



save_buton = Button(text="KAYDET & ŞİFRELE", command=save_and_encrypt_notes)
save_buton.pack(pady=10)

decrypt_buton = Button(text="ŞİFRE ÇÖZ", command=sifre_coz)
decrypt_buton.pack()




window.mainloop()