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
    result = flames_game(name1, name2)
    result_label.config(text="Relationship: " + result)


root = tk.Tk()
root.title("FLAMES GAME")
root.geometry("1080x720")

tk.Label(root, text="Enter Your Name").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter Your Partner's Name").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

tk.Button(root, text="Check Relationship ❤️", command=calculate).pack(pady=20)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack()

root.mainloop()
