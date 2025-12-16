from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
#Password Generator Project
def generating_strong_password():
  letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
  numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
  symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

  nr_letters = random.randint(8, 10)
  nr_symbols = random.randint(2, 4)
  nr_numbers = random.randint(2, 4)


  password_letters = [random.choice(letters) for _ in range(nr_letters)]
  password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
  password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

  password_list = password_letters + password_symbols + password_numbers
  random.shuffle(password_list)

  password = "".join(password_list)
  password_entry.insert(0, password)
  pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = website_entry.get()
    email = user_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }

    if len(website) == 0 and len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left website and password fields empty.")
        return
    elif len(website) == 0:
        messagebox.showwarning(title='Oops', message="Website field cannot be empty.")
        return
    elif len(password) == 0:
        messagebox.showwarning(title='Oops', message="Password field cannot be empty.")
        return
    elif len(password) < 10:
        messagebox.showwarning(title=website, message='weak password, please consider using a stronger one Or click generate password to get a strong password.\n')
    else:
        try:
            with open("data.json", "r") as data_file:
                #Reading old data
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
                messagebox.showinfo(title=website, message='Details have been saved.')
        else:
            #Updating old data with new data
            data.update(new_data)

            with open("data.json", "w") as data_file:
                #Saving updated data
                json.dump(data, data_file, indent=4)
                messagebox.showinfo(title=website, message='Details have been saved')
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)


#----------------------------- FIND PASSWORD ---------------------------#

def find_password():
    website = website_entry.get()

    try:
        with open('data.json') as file:
           data =  json.load(file)
    except FileExistsError:
        messagebox.showerror(title="Error", message="No data file found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f'Email : {email}\n\n Password : {password}')
        elif len(website) == 0:
            messagebox.showinfo(title='Error', message=f'No details exist For the website your trying to search.')
        else:
            messagebox.showinfo(title=website, message=f'no details exist for {website}')
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()

window.title("Paswssword Manager")
window.config(padx=50, pady=50, bg='lightgray')

canvas = Canvas(width=200, height=200, bg='lightgray', bd=0, highlightthickness=0)
logo_imge = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image= logo_imge)
canvas.grid(row=0, column=1)

#Lables

website_lable = Label(text='website :', bg='lightgray', font=("sans-serif", 11))
website_lable.grid(row=1, column=0)


email_user_lable = Label(text="Email/Username : ",bg='lightgray', font=("sans-serif", 11))
email_user_lable.grid(row=2, column=0)

password_lable = Label(text="Password :",bg='lightgray', font=("sans-serif", 11))
password_lable.grid(row=3, column=0)

#Entries

website_entry = Entry(width=38)
website_entry.grid(row=1,column=1, columnspan=2, sticky='w')
website_entry.focus()

user_entry = Entry(width=55)
user_entry.grid(row=2, column=1, columnspan=2)
user_entry.insert(0, "example.123@gmail.com")

password_entry = Entry(width=37)
password_entry.grid(row=3, column=1)



# buttons
pass_button = Button(text="Generate Password", bg="#007BFF", fg='white', bd=0, highlightthickness=0, command=generating_strong_password)
pass_button.grid(row=3, column=2, columnspan=2)

add_button = Button(text="Add", width=47, bg="#1E90FF", fg='white' , command=save)
add_button.grid(row=4, column=1, columnspan=2)

search_btn = Button(text='Search', padx=29,  bd=0, highlightthickness=0, bg="#007BFF", fg='white', command=find_password)
search_btn.grid(row=1, column=2)


window.mainloop()

 # By Abdullah Safi — Personal Password Manager

