import tkinter as tk


# -------- FLAMES LOGIC --------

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

    index = 0

    while len(flames) > 1:
        index = (index + count - 1) % len(flames)
        flames.pop(index)

    return flames[0]


# -------- RESULT EMOJIS --------

emoji_map = {
    "Friends": "🤝",
    "Lovers": "❤️",
    "Affection": "😊",
    "Marriage": "💍",
    "Enemies": "😡",
    "Siblings": "👫"
}


# -------- BUTTON FUNCTIONS --------

def calculate(event=None):
    name1 = entry1.get()
    name2 = entry2.get()

    if name1.strip() == "" or name2.strip() == "":
        result_label.config(text="⚠️ Enter both names bro")
        return

    result = flames_game(name1, name2)
    emoji = emoji_map[result]

    result_label.config(
        text=f"{emoji} Relationship: {result} {emoji}"
    )


def reset():
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    result_label.config(text="")


# -------- GUI --------

root = tk.Tk()
root.title("FLAMES GAME 🔥")
root.configure(bg="#1e1e2f")

# Screen size
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

window_width = int(screen_width * 0.35)
window_height = int(screen_height * 0.45)

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)


# -------- TITLE --------

title = tk.Label(
    root,
    text="🔥 FLAMES Game 🔥",
    font=("Arial", 26, "bold"),
    fg="white",
    bg="#1e1e2f"
)

title.grid(row=0, column=0, columnspan=2, pady=25)


# -------- NAME INPUT --------

tk.Label(root,
         text="Your Name",
         font=("Arial", 12),
         fg="white",
         bg="#1e1e2f").grid(row=1, column=0, pady=10)

entry1 = tk.Entry(root, font=("Arial", 13), width=20)
entry1.grid(row=1, column=1)

tk.Label(root,
         text="Partner Name",
         font=("Arial", 12),
         fg="white",
         bg="#1e1e2f").grid(row=2, column=0, pady=10)

entry2 = tk.Entry(root, font=("Arial", 13), width=20)
entry2.grid(row=2, column=1)


# -------- BUTTONS --------

check_btn = tk.Button(
    root,
    text="Check Relationship 🔥",
    command=calculate,
    font=("Arial", 12, "bold"),
    bg="#ff4d6d",
    fg="white",
    width=20
)

check_btn.grid(row=3, column=0, columnspan=2, pady=20)


reset_btn = tk.Button(
    root,
    text="Reset",
    command=reset,
    font=("Arial", 11),
    width=20
)

reset_btn.grid(row=4, column=0, columnspan=2)


# -------- RESULT --------

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    fg="#00e5ff",
    bg="#1e1e2f"
)

result_label.grid(row=5, column=0, columnspan=2, pady=25)


# -------- ENTER KEY SUPPORT --------

root.bind("<Return>", calculate)


root.mainloop()
