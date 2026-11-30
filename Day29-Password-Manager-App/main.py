from tkinter import *
from tkinter import messagebox
import random
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #


def generate_password():
    """Generate a new random password"""
    letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
               'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h',
               'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    characters = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '+']

    password_letters = [random.choice(letters) for a in range(random.randint(8, 10))]
    password_numbers = [random.choice(numbers) for b in range(random.randint(2, 4))]
    password_chars = [random.choice(characters) for c in range(random.randint(2, 4))]

    password_list = password_letters + password_numbers + password_chars
    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #


def save_data():
    """Save all the data entered by the user, once the Add button is pressed. Make entries clear"""
    website = website_box.get()
    email_userid = email_entry.get()
    saved_password = password_entry.get()

    if website == "" or saved_password == "":
        messagebox.showwarning(title="Oops!", message="Don't leave any fields empty! :)")
    else:
        is_ok = messagebox.askokcancel(title=website,
                                       message=f"These are the details entered: \nEmail: {email_userid}\n"
                                               f"Password: {saved_password}\nIs it ok to save?")
        if is_ok:
            with open("data.txt", "a") as f:
                f.write(f"{website} | {email_userid} | {saved_password} \n")

            website_box.delete(0, END)
            password_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Vindhya's Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
lock_img = PhotoImage(file="game_assets/logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website:")
website_label.grid(row=1, column=0)

website_box = Entry(width=35)
website_box.grid(row=1, column=1, columnspan=2, sticky="EW")
website_box.focus()

email = Label(text="Email/Username:")
email.grid(row=2, column=0)

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2, sticky="EW")
email_entry.insert(0, "example@email.com")

password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

password_entry = Entry(width=19)
password_entry.grid(row=3, column=1, sticky="EW")

generate_button = Button(text="Generate Password", command=generate_password)
generate_button.grid(row=3, column=2)

add_button = Button(text="Add", width=36, command=save_data)
add_button.grid(row=4, column=1, columnspan=2, sticky="EW")

window.mainloop()
