import tkinter as tk
from tkinter import messagebox
import random
from matrix import calculate_parallel


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Parallel Matrix Calculator")
        self.root.geometry("800x400")
        self.root.configure(bg="#1e1e2f")
        self.build_ui()

    def build_ui(self):
        # ---------- TOP ----------
        top = tk.Frame(self.root, bg="#1e1e2f")
        top.pack(pady=10)

        tk.Label(top, text="a:", fg="white", bg="#1e1e2f").pack(side=tk.LEFT)
        self.entry_a = tk.Entry(top, width=8)
        self.entry_a.pack(side=tk.LEFT, padx=5)

        self.size_var = tk.StringVar(value="3")
        tk.Label(top, text="Розмір:", fg="white", bg="#1e1e2f").pack(side=tk.LEFT)
        tk.OptionMenu(top, self.size_var, "2", "3", "4", "5").pack(side=tk.LEFT)

        tk.Button(top, text="Оновити", command=self.rebuild,
                  bg="#444", fg="white").pack(side=tk.LEFT, padx=5)

        # ---------- MATRICES ----------
        self.frame_matrices = tk.Frame(self.root, bg="#1e1e2f")
        self.frame_matrices.pack(pady=10)

        self.entries_MB = None
        self.entries_MC = None
        self.entries_MD = None
        self.entries_B = None
        self.entries_C = None

        self.rebuild()

        # ---------- Кнопка обчислення ----------
        self.calc_button = tk.Button(self.root, text="Обчислити", bg="#4CAF50",
                                     fg="white", width=20, command=self.calculate)
        self.calc_button.pack(pady=10)

    # ---------- MATRIX / VECTOR UI ----------
    def create_matrix(self, frame, n):
        entries = []
        for i in range(n):
            row = []
            for j in range(n):
                e = tk.Entry(frame, width=5, justify="center")
                e.grid(row=i, column=j, padx=2, pady=2)
                row.append(e)
            entries.append(row)
        return entries

    def create_vector(self, frame, n):
        entries = []
        for i in range(n):
            e = tk.Entry(frame, width=5, justify="center")
            e.grid(row=i, column=0, padx=2, pady=2)
            entries.append(e)
        return entries

    def get_matrix(self, entries):
        try:
            return [[float(e.get()) for e in row] for row in entries]
        except:
            messagebox.showerror("Помилка", "Некоректні дані!")
            return None

    def get_vector(self, entries):
        try:
            return [float(e.get()) for e in entries]
        except:
            messagebox.showerror("Помилка", "Некоректні дані!")
            return None

    def fill_random(self, entries):
        for row in entries:
            if isinstance(row, list):
                for e in row:
                    e.delete(0, tk.END)
                    e.insert(0, str(random.randint(1, 9)))
            else:
                row.delete(0, tk.END)
                row.insert(0, str(random.randint(1, 9)))

    # ---------- RESULT ----------
    def display_vector(self, vector):
        win = tk.Toplevel(self.root)
        win.title("Результат A")
        win.configure(bg="#1e1e2f")
        for i, val in enumerate(vector):
            tk.Label(win, text=f"{val:.2f}", bg="#4CAF50", fg="white", width=6)\
                .grid(row=i, column=0, padx=3, pady=3)

    # ---------- LOGIC ----------
    def calculate(self):
        try:
            a = float(self.entry_a.get())
            B = self.get_vector(self.entries_B)
            C = self.get_vector(self.entries_C)
            MB = self.get_matrix(self.entries_MB)
            MC = self.get_matrix(self.entries_MC)
            MD = self.get_matrix(self.entries_MD)

            if None in (B, C, MB, MC, MD):
                return

            result = calculate_parallel(B, MB, C, MC, MD, a)
            self.display_vector(result)

        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    # ---------- REBUILD ----------
    def rebuild(self):
        for widget in self.frame_matrices.winfo_children():
            widget.destroy()

        n = int(self.size_var.get())

        # Vectors B, C
        frame_B = tk.LabelFrame(self.frame_matrices, text="B", bg="#2e2e3f", fg="white")
        frame_B.grid(row=0, column=0, padx=10)
        self.entries_B = self.create_vector(frame_B, n)
        tk.Button(frame_B, text="Випадкові числа", bg="#4CAF50", fg="white",
                  command=lambda: self.fill_random(self.entries_B)).grid(row=n, column=0)

        frame_C = tk.LabelFrame(self.frame_matrices, text="C", bg="#2e2e3f", fg="white")
        frame_C.grid(row=0, column=1, padx=10)
        self.entries_C = self.create_vector(frame_C, n)
        tk.Button(frame_C, text="Випадкові числа", bg="#4CAF50", fg="white",
                  command=lambda: self.fill_random(self.entries_C)).grid(row=n, column=0)

        # Matrices MB, MC, MD
        frame_MB = tk.LabelFrame(self.frame_matrices, text="MB", bg="#2e2e3f", fg="white")
        frame_MB.grid(row=1, column=0, padx=10, pady=10)
        self.entries_MB = self.create_matrix(frame_MB, n)
        tk.Button(frame_MB, text="Випадкові числа", bg="#4CAF50", fg="white",
                  command=lambda: self.fill_random(self.entries_MB)).grid(row=n, column=0, columnspan=n)

        frame_MC = tk.LabelFrame(self.frame_matrices, text="MC", bg="#2e2e3f", fg="white")
        frame_MC.grid(row=1, column=1, padx=10, pady=10)
        self.entries_MC = self.create_matrix(frame_MC, n)
        tk.Button(frame_MC, text="Випадкові числа", bg="#4CAF50", fg="white",
                  command=lambda: self.fill_random(self.entries_MC)).grid(row=n, column=0, columnspan=n)

        frame_MD = tk.LabelFrame(self.frame_matrices, text="MD", bg="#2e2e3f", fg="white")
        frame_MD.grid(row=1, column=2, padx=10, pady=10)
        self.entries_MD = self.create_matrix(frame_MD, n)
        tk.Button(frame_MD, text="Випадкові числа", bg="#4CAF50", fg="white",
                  command=lambda: self.fill_random(self.entries_MD)).grid(row=n, column=0, columnspan=n)