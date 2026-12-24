import tkinter as tk
import random
from tkinter import messagebox

window = tk.Tk()
window.title("Number Guessing Game 🎯")
window.geometry("400x500")
window.configure(bg="#1e1e2e")  # Background color
window.resizable(False, False)

number = random.randint(1, 100)
tries = 0
chances = 7

def check_guess():
    global tries
    try:
        guess = int(entry.get())
    except:
        result_label.config(text="Are number dalo! 😅", fg="yellow")
        return

    tries += 1

    if guess == number:
        result_label.config(text=f"🎉 Correct! {tries} try me!", fg="#00ff88")
        messagebox.showinfo("Jeet Gayi!", f"Tune {tries} try me kar diya!")
        new_game()
    elif guess < number:
        result_label.config(text="📉 Too Low! Upar jao", fg="#ff6b6b")
    else:
        result_label.config(text="📈 Too High! Neeche aao", fg="#ff6b6b")

        diff = abs(guess - number)
    if diff <= 3:
        hint_label.config(text="🔥 Bahut Paas hai!")
    elif diff <= 10:
        hint_label.config(text="🙂 Thoda paas hai")
    else:
        hint_label.config(text="🧊 Bahut door hai")
    
    chance_label.config(text=f"Chance bache: {chances - tries}")


    if tries >= chances:
        messagebox.showinfo("Game Over", f"Number tha: {number}")
        new_game()


def new_game():
    global number, tries
    number = random.randint(1, 100)
    tries = 0
    entry.delete(0, tk.END)
    result_label.config(text="Naya number soch liya hai!", fg="white")
    chance_label.config(text=f"Chance bache: {chances}")
    hint_label.config(text="")

title = tk.Label(window, text="🎯 Guess The Number", font=("Arial", 20, "bold"), bg="#1e1e2e", fg="white")
title.pack(pady=20)

info = tk.Label(window, text="Maine 1 se 100 me number socha hai", font=("Arial", 11), bg="#1e1e2e", fg="#cccccc")
info.pack()

entry = tk.Entry(window, font=("Arial", 18), justify="center", width=10)
entry.pack(pady=20)

btn = tk.Button(window, text="GUESS KARO", font=("Arial", 14, "bold"), bg="#00ff88", fg="black", command=check_guess, width=15, height=2)
btn.pack()

result_label = tk.Label(window, text="Chalo shuru karo!", font=("Arial", 13), bg="#1e1e2e", fg="white")
result_label.pack(pady=20)

hint_label = tk.Label(window, text="", font=("Arial", 11), bg="#1e1e2e", fg="#00ffff")
hint_label.pack()

chance_label = tk.Label(window, text=f"Chance bache: {chances}", font=("Arial", 12), bg="#1e1e2e", fg="yellow")
chance_label.pack()

new_btn = tk.Button(window, text="Naya Game 🔄", font=("Arial", 11), bg="#555555", fg="white", command=new_game)
new_btn.pack(pady=15)
window.bind('<Return>', lambda event: check_guess())
window.mainloop()