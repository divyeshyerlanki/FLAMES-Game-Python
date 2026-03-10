import tkinter as tk


def flames_game(name1, name2):
    name1 = name1.replace(" ", "").lower()
    name2 = name2.replace(" ", "").lower()

    for char in name1[:]:
        if char in name2:
            name1 = name1.replace(char, "", 1)
            name2 = name2.replace(char, "", 1)

    count = len(name1 + name2)

    flames = ["Friends", "Lovers", "Affection",
              "Marriage", "Enemies", "Siblings"]

    while len(flames) > 1:
        split_index = (count % len(flames)) - 1

        if split_index >= 0:
            right = flames[split_index + 1:]
            left = flames[:split_index]
            flames = right + left
        else:
            flames.pop()

    return flames[0]


def calculate():
    name1 = entry1.get()
    name2 = entry2.get()

    if name1.strip() == "" or name2.strip() == "":
        result_label.config(text="Please enter both names!")
        return

    result = flames_game(name1, name2)
    result_label.config(text=f"Relationship: {result}")


def reset():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="")


# -------- GUI --------

root = tk.Tk()
root.title("FLAMES GAME 🔥")

# Auto adjust window size relative to screen
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

window_width = int(screen_width * 0.35)
window_height = int(screen_height * 0.35)

x_position = (screen_width // 2) - (window_width // 2)
y_position = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
root.resizable(False, False)

# Title
tk.Label(root, text="FLAMES Game ❤️", font=("Arial", 22, "bold")).pack(pady=20)

# Name inputs
tk.Label(root, text="Enter Your Name").pack(pady=5)
entry1 = tk.Entry(root, width=30, font=("Arial", 12))
entry1.pack()

tk.Label(root, text="Enter Partner's Name").pack(pady=5)
entry2 = tk.Entry(root, width=30, font=("Arial", 12))
entry2.pack()

# Buttons
tk.Button(root, text="Check Relationship 🔥",
          command=calculate, width=20).pack(pady=15)

tk.Button(root, text="Reset", command=reset, width=20).pack()

# Result
result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="blue")
result_label.pack(pady=20)


if __name__ == "__main__":
    root.mainloop()
