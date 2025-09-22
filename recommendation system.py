import tkinter as tk
from tkinter import ttk

# Recommendation data
recommendations = {
    "movies": {
        "action": ["Mad Max: Fury Road", "John Wick", "The Dark Knight"],
        "comedy": ["The Hangover", "Superbad", "Step Brothers"],
        "romance": ["The Notebook", "La La Land", "Pride & Prejudice"]
    },
    "food": {
        "indian": ["Butter Chicken", "Paneer Tikka", "Biryani"],
        "italian": ["Pizza", "Pasta", "Lasagna"],
        "japanese": ["Sushi", "Ramen", "Tempura"]
    },
    "books": {
        "fantasy": ["Harry Potter", "The Hobbit", "Percy Jackson"],
        "sci-fi": ["Dune", "Ender's Game", "Neuromancer"],
        "mystery": ["Gone Girl", "Sherlock Holmes", "The Girl with the Dragon Tattoo"]
    }
}

questions = [
    "What kind of movies do you like? (action/comedy/romance)",
    "What type of food do you prefer? (indian/italian/japanese)",
    "What genre of books do you enjoy? (fantasy/sci-fi/mystery)"
]

answers = {}

class RecommendationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Smart Recommendation System")
        self.root.geometry("600x500")
        self.root.configure(bg="#f5f7fa")

        # Chat Display
        self.chat_frame = tk.Frame(root, bg="#f5f7fa")
        self.chat_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.text_area = tk.Text(
            self.chat_frame, wrap="word", font=("Segoe UI", 11),
            bg="#ffffff", fg="#333333", relief="flat"
        )
        self.text_area.pack(side="left", fill="both", expand=True)
        self.text_area.configure(state="disabled")

        self.scrollbar = ttk.Scrollbar(
            self.chat_frame, command=self.text_area.yview
        )
        self.scrollbar.pack(side="right", fill="y")
        self.text_area['yscrollcommand'] = self.scrollbar.set

        # Input Field
        self.entry = ttk.Entry(root, font=("Segoe UI", 11))
        self.entry.pack(fill="x", padx=10, pady=5)
        self.entry.bind("<Return>", self.process_input)

        self.question_index = 0
        self.ask_question()

    def ask_question(self):
        if self.question_index < len(questions):
            self.display_message("🤖 Bot", questions[self.question_index])
        else:
            self.show_recommendations()

    def process_input(self, event=None):
        user_input = self.entry.get().strip().lower()
        if user_input:
            self.display_message("🧑 You", user_input)
            if self.question_index == 0:
                answers["movies"] = recommendations["movies"].get(user_input, [])
            elif self.question_index == 1:
                answers["food"] = recommendations["food"].get(user_input, [])
            elif self.question_index == 2:
                answers["books"] = recommendations["books"].get(user_input, [])
            self.question_index += 1
            self.entry.delete(0, tk.END)
            self.ask_question()

    def display_message(self, sender, message):
        self.text_area.configure(state="normal")
        self.text_area.insert(tk.END, f"{sender}: {message}\n\n")
        self.text_area.configure(state="disabled")
        self.text_area.see(tk.END)  # Auto-scroll

    def show_recommendations(self):
        self.display_message("🤖 Bot", "Here are your personalized recommendations 🎉")
        for category, items in answers.items():
            if items:
                self.display_message("📌 " + category.capitalize(),
                                     ", ".join(items))
            else:
                self.display_message("📌 " + category.capitalize(),
                                     "No matches found.")


if __name__ == "__main__":
    root = tk.Tk()
    app = RecommendationApp(root)
    root.mainloop()
