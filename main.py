import tkinter as tk

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Accessible App")
        
        self.label = tk.Label(root, text="Welcome to the Accessible App", role="heading", aria_level="1")
        self.label.pack(pady=10)

        self.button = tk.Button(root, text="Click Me", command=self.on_click, aria_label="Click to perform an action")
        self.button.pack(pady=5)

        self.entry = tk.Entry(root, aria_label="Input field for user text")
        self.entry.pack(pady=5)

        self.label.bind("<FocusIn>", lambda event: self.label.config(role="heading", aria_level="1"))
        self.button.bind("<FocusIn>", lambda event: self.button.config(aria_label="Click to perform an action"))
        self.entry.bind("<FocusIn>", lambda event: self.entry.config(aria_label="Input field for user text"))

        self.root.bind("<FocusIn>", lambda event: self.root.config(aria_live="polite"))

        self.root.config(aria_role="application")

    def on_click(self):
        user_input = self.entry.get()
        self.label.config(text=f"You entered: {user_input}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()