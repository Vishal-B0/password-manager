from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json



def gen_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p','q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
               'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = (
        [choice(letters) for _ in range(randint(8, 10))] +
        [choice(numbers) for _ in range(randint(2, 4))] +
        [choice(symbols) for _ in range(randint(2, 4))]
    )

    shuffle(password_list)
    password = "".join(password_list)

    password_enter.delete(0, END)
    password_enter.insert(0, password)
    pyperclip.copy(password)



def save():
    website = website_enter.get()
    email = email_enter.get()
    password = password_enter.get()

    if not website or not email or not password:
        messagebox.showerror(title="Error", message="Please don't leave any fields empty!")
        return

    new_account = {
        "email": email,
        "password": password
    }

    try:
        with open("password.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}


    if website in data and isinstance(data[website], dict):
        data[website] = [data[website]]

    if website in data:
        data[website].append(new_account)
    else:
        data[website] = [new_account]

    with open("password.json", "w") as file:
        json.dump(data, file, indent=4)

    website_enter.delete(0, END)
    password_enter.delete(0, END)

    messagebox.showinfo(title="Saved", message="Account saved successfully!")
def search():
    website = website_enter.get()
    email_to_search = email_enter.get()

    if not website:
        messagebox.showerror(title="Error", message="Enter a website to search.")
        return
    if not email_to_search:
        messagebox.showerror(title="Error", message="Enter an email to search.")
        return

    try:
        with open("password.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        messagebox.showerror(title="Error", message="No data file found.")
        return

    if website in data:

        if isinstance(data[website], dict):
            data[website] = [data[website]]

        accounts = data[website]

        for account in accounts:
            if account['email'] == email_to_search:
                messagebox.showinfo(
                    title=f"{website} - {email_to_search}",
                    message=f"Email: {account['email']}\nPassword: {account['password']}"
                )
                pyperclip.copy(account['password'])
                return

        messagebox.showerror(
            title="Not Found",
            message=f"No account for {email_to_search} on {website}."
        )

    else:
        messagebox.showerror(title="Not Found", message=f"No details for {website}.")


window = Tk()
window.title("Password Manager")
window.config(padx=30, pady=30)

canvas = Canvas(width=200, height=200, highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=0, columnspan=3)

Label(text="Website:").grid(row=1, column=0, pady=5)
Label(text="Email/Username:").grid(row=2, column=0, pady=5)
Label(text="Password:").grid(row=3, column=0, pady=5)

website_enter = Entry(width=24)
website_enter.grid(row=1, column=1, sticky="ew", pady=5)
website_enter.focus()

email_enter = Entry(width=42)
email_enter.grid(row=2, column=1, columnspan=2, sticky="ew", pady=5)

password_enter = Entry(width=24)
password_enter.grid(row=3, column=1, sticky="ew", pady=5)

Button(text="Search", width=14, command=search).grid(row=1, column=2, pady=5)
Button(text="Generate Password", width=14, command=gen_password).grid(row=3, column=2, pady=5)
Button(text="Add Password", width=36, command=save).grid(row=4, column=1, columnspan=2, pady=10)

window.mainloop()