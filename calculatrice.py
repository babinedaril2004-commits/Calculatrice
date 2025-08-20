import tkinter as tk
from tkinter import messagebox
import ast
import operator as op


OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Mod: op.mod,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}

def eval_expr(expr: str) -> float:
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise ValueError("Expression invalide") from e
    return _eval(tree.body)

def _eval(node):
    if isinstance(node, ast.Num):
        return node.n
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Constante non numérique")
    if isinstance(node, ast.BinOp):
        left = _eval(node.left)
        right = _eval(node.right)
        op_type = type(node.op)
        if op_type not in OPS:
            raise ValueError("Opération non autorisée")
        return OPS[op_type](left, right)
    if isinstance(node, ast.UnaryOp):
        operand = _eval(node.operand)
        op_type = type(node.op)
        if op_type not in OPS:
            raise ValueError("Opération unaire non autorisée")
        return OPS[op_type](operand)
    raise ValueError("Expression non autorisée")

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculatrice")
        self.resizable(False, False)
        self._build_ui()

    def _build_ui(self):
        self.entry = tk.Entry(self, font=("Segoe UI", 18), justify="right", bd=8, relief="groove")
        self.entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")
        self.entry.focus()

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3), ("%", 1, 4),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3), ("**", 2, 4),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), ("(", 3, 4),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3), (")", 4, 4),
            ("C", 5, 0), ("⌫", 5, 1, 2),
        ]

        for spec in buttons:
            text, r, c = spec[0], spec[1], spec[2]
            cs = spec[3] if len(spec) > 3 else 1
            btn = tk.Button(self, text=text, font=("Segoe UI", 14), bd=2, relief="ridge",
                            command=lambda t=text: self.on_button(t))
            btn.grid(row=r, column=c, columnspan=cs, sticky="nsew", padx=5, pady=5, ipadx=5, ipady=5)

        # Grid weights
        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        for j in range(5):
            self.grid_columnconfigure(j, weight=1)

        # Bindings clavier
        self.bind("<Return>", lambda e: self.on_button("="))
        self.bind("<BackSpace>", lambda e: self.on_button("⌫"))
        self.bind("<Escape>", lambda e: self.on_button("C"))

    def on_button(self, char: str):
        if char == "C":
            self.entry.delete(0, tk.END)
            return
        if char == "⌫":
            cur = self.entry.get()
            if cur:
                self.entry.delete(len(cur)-1, tk.END)
            return
        if char == "=":
            expr = self.entry.get().strip()
            if not expr:
                return
            try:
                result = eval_expr(expr)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                self.entry.delete(0, tk.END)
                self.entry.insert(0, str(result))
            except Exception as e:
                messagebox.showerror("Erreur", f"{e}")
            return
        # Sinon, insérer le caractère
        self.entry.insert(tk.END, char)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
