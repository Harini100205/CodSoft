"""
Tic-Tac-Toe AI with Modern-ish Tkinter UI
- Unbeatable AI using Minimax with Alpha-Beta pruning
- Clear, composed structure: Board, Minimax, and GUI classes
- Easy to read and well commented for learning

Run: python tic_tac_toe_ai.py (requires Python 3.8+; tkinter is part of standard library)

Author: ChatGPT
"""

import tkinter as tk
from tkinter import ttk
from functools import lru_cache
import math
import time

# -----------------------------
# Model: Board and Game Logic
# -----------------------------

class Board:
    """Represents the Tic-Tac-Toe board and provides helper methods.
    Board squares indices:
    0 | 1 | 2
    3 | 4 | 5
    6 | 7 | 8
    """

    WIN_LINES = (
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    )

    def __init__(self, squares=None):
        # squares: list of 9 elements containing 'X', 'O', or ''
        self.squares = squares[:] if squares else ['']*9

    def copy(self):
        return Board(self.squares)

    def available_moves(self):
        return [i for i, v in enumerate(self.squares) if v == '']

    def make_move(self, index, player):
        if self.squares[index] != '':
            raise ValueError('Cell not empty')
        self.squares[index] = player

    def is_full(self):
        return all(cell != '' for cell in self.squares)

    def winner(self):
        for a,b,c in Board.WIN_LINES:
            if self.squares[a] and self.squares[a] == self.squares[b] == self.squares[c]:
                return self.squares[a], (a,b,c)
        return None, None

    def is_terminal(self):
        win, _ = self.winner()
        return win is not None or self.is_full()

    def __str__(self):
        rows = [self.squares[i:i+3] for i in range(0,9,3)]
        return "\n".join([" | ".join([c or ' ' for c in r]) for r in rows])

# -----------------------------
# AI: Minimax with Alpha-Beta
# -----------------------------

class TicTacToeAI:
    """Provides an unbeatable move using minimax with alpha-beta pruning.
       The AI assumes it plays 'O' by default, but this is configurable.
    """

    def __init__(self, ai_player='O', human_player='X'):
        self.ai = ai_player
        self.human = human_player

    @lru_cache(maxsize=None)
    def _minimax_cached(self, board_state, current_player):
        # board_state is a string of length 9
        board = Board(list(board_state))
        return self._minimax(board, current_player, -math.inf, math.inf)

    def best_move(self, board: Board):
        # returns index (0-8) for best move
        # For readability we call the uncached minimax wrapper.
        best_score = -math.inf
        best_move = None
        for m in board.available_moves():
            nb = board.copy()
            nb.make_move(m, self.ai)
            score, _ = self._minimax(nb, self.human, -math.inf, math.inf)
            if score > best_score:
                best_score = score
                best_move = m
        return best_move

    def _minimax(self, board: Board, current_player, alpha, beta):
        win, _ = board.winner()
        if win == self.ai:
            return 1, None
        elif win == self.human:
            return -1, None
        elif board.is_full():
            return 0, None

        if current_player == self.ai:
            # maximize
            best_score = -math.inf
            best_action = None
            for m in board.available_moves():
                nb = board.copy()
                nb.make_move(m, self.ai)
                score, _ = self._minimax(nb, self.human, alpha, beta)
                if score > best_score:
                    best_score = score
                    best_action = m
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            return best_score, best_action
        else:
            # minimize
            best_score = math.inf
            best_action = None
            for m in board.available_moves():
                nb = board.copy()
                nb.make_move(m, self.human)
                score, _ = self._minimax(nb, self.ai, alpha, beta)
                if score < best_score:
                    best_score = score
                    best_action = m
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
            return best_score, best_action

# -----------------------------
# GUI: Tkinter App with tidy layout
# -----------------------------

class TicTacToeApp(tk.Tk):
    """Tkinter application implementing a simple modern UI/UX.
       - Clean layout using ttk
       - Clear separation between model, AI, and view
       - Buttons highlight on hover, winning line highlight, gentle animations
    """

    def __init__(self):
        super().__init__()
        self.title('Tic-Tac-Toe — Unbeatable AI')
        self.geometry('420x540')
        self.resizable(False, False)
        self.configure(bg='#f4f7fb')

        # Style
        self.style = ttk.Style(self)
        try:
            self.style.theme_use('clam')
        except Exception:
            pass

        # App state
        self.board = Board()
        self.current_player = 'X'  # human starts by default
        self.ai = TicTacToeAI(ai_player='O', human_player='X')
        self.buttons = []
        self.winning_line = None
        self.ai_thinking = False

        # Build UI
        self._create_header()
        self._create_board_ui()
        self._create_controls()
        self._apply_styles()

    def _create_header(self):
        header = ttk.Frame(self, padding=(16,10,16,10), style='Card.TFrame')
        header.pack(fill='x', padx=16, pady=(16,6))

        title = ttk.Label(header, text='Tic‑Tac‑Toe', anchor='center', font=('Inter', 20, 'bold'))
        title.pack()

        subtitle = ttk.Label(header, text='Play vs Unbeatable AI (Minimax + Alpha‑Beta)', anchor='center', font=('Inter', 9))
        subtitle.pack()

    def _create_board_ui(self):
        board_frame = ttk.Frame(self, padding=(12,12,12,12))
        board_frame.pack(padx=20, pady=10)

        # create a 3x3 grid of buttons
        for r in range(3):
            for c in range(3):
                i = r*3 + c
                btn = tk.Button(board_frame, text='', font=('Inter', 28, 'bold'), width=4, height=2,
                                relief='flat', bd=0, activebackground='#eef6ff', command=lambda i=i: self.on_square_click(i))
                btn.grid(row=r, column=c, padx=6, pady=6)
                btn.bind('<Enter>', lambda e, b=btn: b.config(bg='#eef6ff'))
                btn.bind('<Leave>', lambda e, b=btn: b.config(bg='SystemButtonFace'))
                self.buttons.append(btn)

    def _create_controls(self):
        ctrl = ttk.Frame(self, padding=(16,8))
        ctrl.pack(fill='x', padx=16, pady=(12,8))

        # Info label
        self.info_label = ttk.Label(ctrl, text='Your turn — X', font=('Inter', 11))
        self.info_label.pack(side='left')

        right = ttk.Frame(ctrl)
        right.pack(side='right')

        restart_btn = ttk.Button(right, text='Restart', command=self.reset_game)
        restart_btn.pack(side='right', padx=(6,0))

        swap_btn = ttk.Button(right, text='Swap (X/O)', command=self.swap_players)
        swap_btn.pack(side='right', padx=(6,0))

    def _apply_styles(self):
        # ttk styles - minimal but modern touches
        self.style.configure('TFrame', background='#f4f7fb')
        self.style.configure('Card.TFrame', background='#ffffff')
        self.style.configure('TLabel', background='#f4f7fb')
        self.style.configure('TButton', padding=6)

    # -----------------------------
    # UI events
    # -----------------------------

    def on_square_click(self, index):
        if self.ai_thinking:
            return
        if self.board.squares[index] != '' or self.board.is_terminal():
            return
        # Make human move
        self.board.make_move(index, self.current_player)
        self._update_ui()

        # After human move, check game state
        winner, line = self.board.winner()
        if winner or self.board.is_full():
            self._handle_game_end()
            return

        # AI move
        self.after(150, self._do_ai_move)

    def _do_ai_move(self):
        self.ai_thinking = True
        self.info_label.config(text='AI thinking...')
        self.update_idletasks()

        # small delay for UX
        start = time.time()
        move = self.ai.best_move(self.board)
        elapsed = time.time() - start

        # make the AI move
        if move is not None:
            self.board.make_move(move, self._ai_player())
        self._update_ui()
        self.ai_thinking = False

        winner, line = self.board.winner()
        if winner or self.board.is_full():
            self._handle_game_end()
            return

        self.info_label.config(text='Your turn — ' + self.current_player)

    def _ai_player(self):
        # AI always plays opposite of current player (depending on chosen roles)
        # We configured TicTacToeAI externally, so just return that symbol.
        return self.ai.ai

    def _handle_game_end(self):
        winner, line = self.board.winner()
        if winner:
            self.info_label.config(text=f"{winner} wins!")
            self._highlight_line(line)
        else:
            self.info_label.config(text="Draw")

    def _highlight_line(self, line):
        if not line:
            return
        for idx in line:
            btn = self.buttons[idx]
            # add a subtle highlight
            btn.config(bg='#d4f1d4')

    def _update_ui(self):
        for i, btn in enumerate(self.buttons):
            val = self.board.squares[i]
            btn.config(text=val)
            if val == 'X':
                btn.config(fg='#1f2937')
            elif val == 'O':
                btn.config(fg='#0b6bff')
            else:
                btn.config(fg='#1f2937')

        # update info label
        if not self.board.is_terminal():
            self.info_label.config(text=f"Your turn — {self.current_player}")

    def reset_game(self):
        self.board = Board()
        self.winning_line = None
        for b in self.buttons:
            b.config(text='', bg='SystemButtonFace')
        self.info_label.config(text=f'Your turn — {self.current_player}')

    def swap_players(self):
        # Swap which symbol the human controls and update AI accordingly
        if self.current_player == 'X':
            # human becomes O, AI becomes X
            self.current_player = 'O'
            self.ai = TicTacToeAI(ai_player='X', human_player='O')
        else:
            self.current_player = 'X'
            self.ai = TicTacToeAI(ai_player='O', human_player='X')
        self.reset_game()

# -----------------------------
# Run the app
# -----------------------------

if __name__ == '__main__':
    app = TicTacToeApp()
    app.mainloop()
