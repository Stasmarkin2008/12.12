from tkinter import *
from tkinter import messagebox
from sqlalchemy import create_engine, select
from PIL import ImageTk, Image
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

engine=create_engine('sqlite:///base.db')

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__='users'
    id_user:Mapped[int]=mapped_column(primary_key=True)
    user:Mapped[str]
    login:Mapped[str]
    password:Mapped[str]
    id_role:Mapped[str]

class Roles(Base):
    __tablename__='roles'
    id_role:Mapped[int]=mapped_column(primary_key=True)
    role:Mapped[str]

class Tovar(Base):
    __tablename__ = 'tovars'
    id_tovar: Mapped[int] = mapped_column(primary_key=True)
    artikul: Mapped[str]
    name: Mapped[str]
    ed_izm: Mapped[str]
    price: Mapped[float]
    postavshik: Mapped[str]
    proizvoditel: Mapped[str]
    kategoria: Mapped[str]
    skidka: Mapped[int]
    kolichestvo: Mapped[int]
    opisanie: Mapped[str]
    foto: Mapped[str]


def aft(login, password):
    with Session(engine) as session:
        return session.scalars(
            select(User).where(User.login==login, User.password==password)
                              ).first()
    
def dan(login, password):
    user=aft(login.get(), password.get())
    if user is None:
        messagebox.showerror('Ошибка', 'Неверный логин пароль')
    else:
        return log(user)
def log(user):
    root.title('Главная')
    loginFrame.pack_forget()
    if user:
        with Session(engine) as session:
            role=session.get(Roles, user.id_role)
        name.config(text=f'Вы вошли как {user.user}')
        Label(glav, text=f'{role.role}', font=('Calibri', 12)).pack(side=TOP, anchor='ne', pady=10, padx=10)
    else:
        name.config(text='Вы вошли как гость')
    glav.pack(fill=BOTH, expand=True)

def logg():
    dan(login, password)

def gos():
    log(None)

    
root=Tk()
root.geometry('600x500')
root.title('Вход')
photo = ImageTk.PhotoImage(file='icon.png')
root.iconphoto(True, photo)
loginFrame=Frame(root)
Label(loginFrame, text='Логин', font=('Calibri', 12)).pack(pady=10)
login=Entry(loginFrame)
login.pack(pady=10)
Label(loginFrame, text='Пароль', font=('Calibri', 12)).pack(pady=10)
password=Entry(loginFrame, show='*')
password.pack(pady=10)
Button(loginFrame, text='вход', command=logg, font=('Calibri', 12)).pack(pady=10)
Button(loginFrame, text='войти как гость', command=gos, font=('Calibri', 12)).pack(pady=10)
loginFrame.pack()

glav=Frame(root)
img = Image.open('icon.png').convert("RGBA")
img = img.resize((70, 70), Image.Resampling.LANCZOS)
photo = ImageTk.PhotoImage(img)
img_label = Label(glav, image=photo)
img_label.place(x=10, y=10)
img_label.image = photo   
name=Label(glav, text='', font=('Calibri', 12))
name.pack(side=TOP, anchor='ne', pady=10, padx=10)


root.mainloop()