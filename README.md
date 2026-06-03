Here's a simple **Number Guessing Game with a GUI using Tkinter** in Python. The program randomly selects a number, and the player tries to guess it through a graphical interface.

```python
import tkinter as tk
from tkinter import messagebox
import random

# Generate a random number
secret_number = random.randint(1, 100)

def check_guess():
    global secret_number

    try:
        guess = int(entry.get())

        if guess < secret_number:
            result_label.config(text="Too low! Try again.", fg="blue")
        elif guess > secret_number:
            result_label.config(text="Too high! Try again.", fg="red")
        else:
            messagebox.showinfo("Congratulations!", "You guessed the correct number!")
            secret_number = random.randint(1, 100)
            result_label.config(text="New game started! Guess a number.", fg="green")

        entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("350x250")
root.resizable(False, False)

# Title
title_label = tk.Label(root, text="Number Guessing Game", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Instructions
instruction_label = tk.Label(root, text="Guess a number between 1 and 100")
instruction_label.pack()

# Entry box
entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

# Guess button
guess_button = tk.Button(root, text="Check Guess", command=check_guess)
guess_button.pack()

# Result label
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=15)

# Run application
root.mainloop()
```

### Features

* Random number generated between **1 and 100**
* GUI built with **Tkinter**
* Feedback:

  * "Too low"
  * "Too high"
  * Correct guess message
* Automatic new game after a correct guess
* Input validation for non-numeric entries

### Possible Enhancements

* Add a **guess counter**
* Show the **number of attempts** when the player wins
* Add **difficulty levels** (Easy, Medium, Hard)
* Include a **Reset Game** button
* Keep track of the **best score (fewest guesses)**
# Number-Guessing-Game-with-GUI-Tkinter-
