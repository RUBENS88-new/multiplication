import tkinter as tk
import random

class MultiplicationGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Умножарик")
        self.configure(bg="#f0f8ff")
        self.resizable(False, False)

        self.correct = 0
        self.total = 0

        self.question_label = tk.Label(self, text="", font=("Helvetica", 24), bg="#f0f8ff")
        self.question_label.pack(pady=20)

        self.answer_var = tk.StringVar()
        self.answer_entry = tk.Entry(self, textvariable=self.answer_var, font=("Helvetica", 18))
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind("<Return>", lambda event: self.check_answer())

        self.feedback_label = tk.Label(self, text="", font=("Helvetica", 16), bg="#f0f8ff")
        self.feedback_label.pack(pady=10)

        self.score_label = tk.Label(self, text="", font=("Helvetica", 16), bg="#f0f8ff")
        self.score_label.pack(pady=10)

        self.next_button = tk.Button(self, text="Ответить", command=self.check_answer,
                                     font=("Helvetica", 16), bg="#add8e6", activebackground="#87cefa")
        self.next_button.pack(pady=20)

        self.new_question()

    def new_question(self):
        self.a = random.randint(1, 10)
        self.b = random.randint(1, 10)
        self.question_label.config(text=f"Сколько будет {self.a} × {self.b}?")
        self.answer_var.set("")
        self.feedback_label.config(text="")
        self.answer_entry.focus_set()

    def check_answer(self):
        try:
            answer = int(self.answer_var.get())
            if answer == self.a * self.b:
                self.correct += 1
                self.feedback_label.config(text="Правильно!", fg="green")
            else:
                self.feedback_label.config(text=f"Неверно, {self.a} × {self.b} = {self.a * self.b}", fg="red")
            self.total += 1
            self.score_label.config(text=f"Счет: {self.correct}/{self.total}")
            self.after(1000, self.new_question)
        except ValueError:
            self.feedback_label.config(text="Введите число", fg="orange")
            self.answer_var.set("")
            self.answer_entry.focus_set()

if __name__ == "__main__":
    app = MultiplicationGame()
    app.mainloop()
