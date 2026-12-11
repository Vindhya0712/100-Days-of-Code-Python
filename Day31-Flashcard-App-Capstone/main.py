import tkinter
from tkinter import PhotoImage

window = tkinter.Tk()
window.title("Vindhya's Flashcard App")
window.config(padx=50, pady=50)

canvas = tkinter.Canvas(height=526, width=850)
card_front = PhotoImage(file="game_assets/card_front.png")
canvas.create_image(375, 250, image=card_front)
canvas.grid(row=0, column=0, columnspan=2, sticky="EW")

right = PhotoImage(file="game_assets/right.png")
wrong = PhotoImage(file="game_assets/wrong.png")

right_button = tkinter.Button(image=right, highlightthickness=0)
right_button.grid(row=1, column=1)
wrong_button = tkinter.Button(image=wrong, highlightthickness=0)
wrong_button.grid(row=1, column=0)


window.mainloop()