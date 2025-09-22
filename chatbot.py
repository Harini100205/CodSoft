"""
Rule-Based Chatbot with Modern Tkinter UI
- Simple predefined rules using if-else and pattern matching
- Clean, modern Tkinter interface with chat bubbles
- Easy to read and extend for learning basics of NLP

Run: python rule_based_chatbot_ui.py

Author: ChatGPT
"""

import tkinter as tk
from tkinter import ttk
import re

# -----------------------------
# Rule-based chatbot logic
# -----------------------------
class RuleBasedChatbot:
    def __init__(self):
        self.rules = [
            (r"hi|hello|hey", "Hello! How can I help you today?"),
            (r"how are you", "I'm just a bot, but I'm doing great! How about you?"),
            (r"your name", "I'm a simple rule-based chatbot!"),
            (r"bye|goodbye", "Goodbye! Have a nice day!"),
            (r"thank you|thanks", "You're welcome! 😊"),
        ]

    def get_response(self, user_input: str) -> str:
        user_input = user_input.lower()
        for pattern, response in self.rules:
            if re.search(pattern, user_input):
                return response
        return "I'm not sure how to respond to that. Can you rephrase?"

# -----------------------------
# Chatbot UI (Tkinter)
# -----------------------------
class ChatbotApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rule-Based Chatbot")
        self.geometry("500x600")
        self.configure(bg="#f4f7fb")
        self.resizable(False, False)

        self.bot = RuleBasedChatbot()

        self._create_widgets()
        self._apply_styles()

    def _create_widgets(self):
        # Header
        header = ttk.Frame(self, padding=(16, 10), style="Card.TFrame")
        header.pack(fill="x")
        title = ttk.Label(header, text="Rule-Based Chatbot", font=("Inter", 16, "bold"))
        title.pack(anchor="center")

        # Chat area
        self.chat_frame = tk.Frame(self, bg="#ffffff", bd=0)
        self.chat_frame.pack(fill="both", expand=True, padx=16, pady=10)

        self.canvas = tk.Canvas(self.chat_frame, bg="#ffffff", bd=0, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.chat_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#ffffff")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Input area
        input_frame = ttk.Frame(self, padding=(12, 6))
        input_frame.pack(fill="x", side="bottom")

        self.user_input = ttk.Entry(input_frame, font=("Inter", 11))
        self.user_input.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.user_input.bind("<Return>", self._on_enter)

        send_btn = ttk.Button(input_frame, text="Send", command=self._on_send)
        send_btn.pack(side="right")

    def _apply_styles(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("TFrame", background="#f4f7fb")
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("TLabel", background="#f4f7fb")
        style.configure("TButton", padding=6)

    # -----------------------------
    # Chat functions
    # -----------------------------
    def _add_message(self, message, sender="user"):
        bubble = tk.Frame(self.scrollable_frame, bg="#0b6bff" if sender == "user" else "#e5e7eb",
                          padx=10, pady=6)
        bubble.pack(anchor="e" if sender == "user" else "w", pady=4, padx=6)

        msg = tk.Label(bubble, text=message, wraplength=350, justify="left",
                       font=("Inter", 11), bg=bubble["bg"], fg="#ffffff" if sender == "user" else "#111827")
        msg.pack()

        # Auto-scroll to bottom
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def _on_enter(self, event):
        self._on_send()

    def _on_send(self):
        user_text = self.user_input.get().strip()
        if not user_text:
            return

        # Show user message
        self._add_message(user_text, sender="user")
        self.user_input.delete(0, tk.END)

        # Get bot response
        response = self.bot.get_response(user_text)
        self.after(400, lambda: self._add_message(response, sender="bot"))

# -----------------------------
# Run the app
# -----------------------------
if __name__ == "__main__":
    app = ChatbotApp()
    app.mainloop()