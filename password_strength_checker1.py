import tkinter as tk

def check_password():
    password = entry.get()

    b = len(password)
    c = 0
    d = 0

    for letter in password:
        if letter.isalpha():
            c += 1
            break

    for letter in password:
        if letter.isnumeric():
            d += 1
            break

    if (b > 8 and d == 1 and c == 1 and
        ("!" in password or "@" in password or "#" in password or
         "$" in password or "&" in password or "*" in password) and
        password.lower() != password):

        result.config(text="Strong Password")
    else:
        result.config(text="Weak Password")


root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x350")


label = tk.Label(root, text="Enter Password", font=("Arial", 16))
label.pack(pady=10)

entry = tk.Entry(root, show="*", font=("Arial", 16))
entry.pack()

button = tk.Button(root, text="Check Password", command=check_password, font=("Arial", 16))
button.pack(pady=10)
instruction = tk.Label(
    root,
    text="Password must:\n" 
         "* Be more than 8 characters\n"
         "* Contain a letter\n"
         "* Contain a number\n"
         "* Contain a special character (!@#$&*)\n"
         "* Contain an uppercase letter" ,font=("Arial", 14), justify="left",
    anchor="w") 
instruction.pack(pady=5)

result = tk.Label(root, text="", font=("Arial", 16))
result.pack()

root.mainloop()