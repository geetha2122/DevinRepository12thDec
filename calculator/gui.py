"""Tkinter GUI for the calculator app."""

import tkinter as tk

from .evaluator import EvaluationError, evaluate, format_result

_BUTTONS = [
    ("C", "(", ")", "⌫"),
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+"),
]


class CalculatorApp(tk.Tk):
    """Main calculator window."""

    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)

        self._expression = tk.StringVar()
        display = tk.Entry(
            self,
            textvariable=self._expression,
            font=("TkDefaultFont", 20),
            justify="right",
            width=16,
        )
        display.grid(row=0, column=0, columnspan=4, padx=8, pady=8, sticky="ew")
        display.bind("<Return>", lambda _event: self.calculate())
        display.bind("<KP_Enter>", lambda _event: self.calculate())
        display.focus_set()

        for row, labels in enumerate(_BUTTONS, start=1):
            for col, label in enumerate(labels):
                tk.Button(
                    self,
                    text=label,
                    width=5,
                    height=2,
                    command=lambda text=label: self._on_button(text),
                ).grid(row=row, column=col, padx=2, pady=2)

    def _on_button(self, text: str):
        if text == "C":
            self._expression.set("")
        elif text == "⌫":
            self._expression.set(self._expression.get()[:-1])
        elif text == "=":
            self.calculate()
        else:
            self._expression.set(self._expression.get() + text)

    def calculate(self):
        """Evaluate the current expression and show the result."""
        expression = self._expression.get()
        try:
            result = evaluate(expression)
        except EvaluationError as exc:
            self._expression.set(f"Error: {exc}")
        else:
            self._expression.set(format_result(result))


def run_gui():
    """Create and run the calculator GUI."""
    app = CalculatorApp()
    app.mainloop()
