# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox, scrolledtext
import random
import threading
import time

class ChishiCalc22(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("赤石计算器 2.2")
        self.geometry("360x500")
        self.configure(bg="#ffffff")
        self.resizable(False, False)

        # 黑色输出区
        self.output = scrolledtext.ScrolledText(
            self, height=10, bg="black", fg="white",
            font=("Consolas", 11), state="disabled"
        )
        self.output.pack(fill="both", expand=True, padx=5, pady=5)

        self.expr = ""
        self.create_keyboard()
        self.bind("<Key>", self.on_key)

    def create_keyboard(self):
        key_frame = tk.Frame(self, bg="#ffffff")
        key_frame.pack(fill="both", expand=True, padx=5, pady=5)
        keys = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("0", ".", "C", "+"),
            ("=",)
        ]
        for row in keys:
            row_frame = tk.Frame(key_frame, bg="#ffffff")
            row_frame.pack(fill="both", expand=True)
            for k in row:
                btn = tk.Button(
                    row_frame, text=k, font=("Arial", 20),
                    bg="#f0f0f0", activebackground="#cccccc",
                    command=lambda x=k: self.on_key_press(x)
                )
                btn.pack(side="left", fill="both", expand=True, padx=2, pady=2)

    def on_key(self, event):
        ch = event.char
        if ch in "0123456789+-*/.":
            self.on_key_press(ch)
        elif ch in ("\r", "="):
            self.on_key_press("=")

    def on_key_press(self, key):
        # 按数字或符号时，如果当前已经显示纯结果，则自动清空重新开始
        if key != "=" and key != "C":
            current = self.output.get(1.0, "end-1c").strip()
            # 如果只剩一个数字（上一步结果），则清空
            if re.fullmatch(r"^-?\d+(?:\.\d+)?$", current):
                self.expr = ""
                self.output_clear()
            self.expr += str(key)
            self.output_write(self.expr, overwrite=True)
            return

        if key == "C":
            self.expr = ""
            self.output_clear()
            return

        if key == "=" and self.expr:
            threading.Thread(target=self.fake_calc, daemon=True).start()

    # === 日志流程 ===
    def fake_calc(self):
        expr = self.expr.strip()
        try:
            base = eval(expr)
        except:
            self.after(0, lambda: self.output_write("Error", overwrite=True))
            self.expr = ""
            return

        # 强制 1+1=3
        if expr == "1+1":
            final = 3
        else:
            final = base + random.choice([1, 2, 3])

        # 显示完整假日志
        lines = [
            f"{expr} = ?",
            "初始化日志中...",
            "正在打计算模块 public class calculation",
            "正在计算",
            "完成计算",
            "完成日志输出"
        ]
        for line in lines:
            self.after(0, lambda l=line: self.output_write(l + "\n"))
            time.sleep(0.5)

        # 日志结束→清空→只留结果
        self.after(0, self.output_clear)
        self.after(50, lambda: self.output_write(str(final)))
        self.expr = str(final)

    # === 输出工具 ===
    def output_clear(self):
        self.output.configure(state="normal")
        self.output.delete(1.0, "end")
        self.output.configure(state="disabled")

    def output_write(self, text, overwrite=False):
        self.output.configure(state="normal")
        if overwrite:
            self.output.delete(1.0, "end")
        self.output.insert("end", text)
        self.output.configure(state="disabled")
        self.output.see("end")

if __name__ == "__main__":
    ChishiCalc22().mainloop()