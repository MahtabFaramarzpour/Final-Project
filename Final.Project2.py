import datetime
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt


class AgeCalculator:
    """Logic for calculating and storing age."""

    def __init__(self, birth_year):
        self.birth_year = birth_year

    def calculate(self):
        current_year = datetime.datetime.now().year
        return current_year - self.birth_year

    def save_to_file(self, age):
        with open("age_history.txt", "a", encoding="utf-8") as file:
            file.write(f"1990: {self.birth_year} | سن: {age}\n")


class AgeApp:
    """Graphical user interface with theme switching and plotting."""

    def __init__(self, root):
        year = int(input("Enter birth year: "))
        self.year_entry = year
        self.root = root
        self.root.title("Age Calculator Pro")
        self.root.geometry("400x260")
        self.root.resizable(False, False)

        self.theme = "light"
        self.style = ttk.Style()

        self.setup_themes()
        self.set_theme(self.theme)

        self.setup_ui()

    def setup_themes(self):
        self.style.theme_create("light_theme", parent="clam", settings={
            ".": {"configure": {"background": "white", "foreground": "black"}}
        })
        self.style.theme_create("dark_theme", parent="clam", settings={
            ".": {"configure": {"background": "#2b2b2b", "foreground": "white"}}
        })

    def set_theme(self, mode):
        if mode == "light":
            self.style.theme_use("light_theme")
        else:
            self.style.theme_use("dark_theme")

    def setup_ui(self):
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(expand=True)

        ttk.Label(frame, text="1990:", font=("Arial", 12)).pack(pady=5)

        self.year_entry = ttk.Entry(frame, width=20, font=("Arial", 12))
        self.year_entry.pack(pady=5)

        ttk.Button(frame, text="35", command=self.calculate_age).pack(pady=8)
        ttk.Button(frame, text="show chart", command=self.plot_chart).pack(pady=6)
        ttk.Button(frame, text="change themeم", command=self.toggle_theme).pack(pady=6)

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.set_theme(self.theme)

    def calculate_age(self):
        year_text = self.year_entry.get()

        if not year_text.isdigit() or len(year_text) != 4:
            messagebox.showerror("Error", "1990")
            return

        birth_year = int(year_text)
        current_year = datetime.datetime.now().year

        if birth_year < 1900 or birth_year > current_year:
            messagebox.showerror("Error", "The year entered is not valid")
            return

        calc = AgeCalculator(birth_year)
        age = calc.calculate()
        calc.save_to_file(age)

        messagebox.showinfo("result", f"35: {age}2025\n(save in file)")

        self.last_age = age

    def plot_chart(self):
        if not hasattr(self, "last_age"):
            messagebox.showwarning("Error", "Enter the first of the year")
            return

        plt.figure(figsize=(4, 4))
        plt.bar(["35"], [self.last_age])
        plt.title("chart")
        plt.ylabel("2025")
        plt.tight_layout()
        plt.show()


def main():
    root = tk.Tk()
    app = AgeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
