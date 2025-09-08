import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator - Product developed by: Mr. Mughees ur Rehman")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#2c3e50')

        # Variables
        self.current = "0"
        self.total = 0
        self.operation = ""
        self.new_num = True
        self.history = []

        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#34495e', height=40)
        header_frame.pack(fill='x', padx=5, pady=5)
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Product developed by: Mr. Mughees ur Rehman",
                                font=('Arial', 10, 'italic'), fg='#ecf0f1', bg='#34495e')
        header_label.pack(expand=True)

        # Display frame
        display_frame = tk.Frame(self.root, bg='#2c3e50')
        display_frame.pack(fill='x', padx=10, pady=5)

        # Current calculation display
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Entry(display_frame, textvariable=self.display_var,
                                font=('Arial', 20, 'bold'), justify='right',
                                bg='#ecf0f1', fg='#2c3e50', bd=0, relief='flat',
                                state='readonly')
        self.display.pack(fill='x', ipady=10)

        # Operation display
        self.operation_var = tk.StringVar()
        self.operation_display = tk.Label(display_frame, textvariable=self.operation_var,
                                          font=('Arial', 10), fg='#95a5a6', bg='#2c3e50',
                                          anchor='e')
        self.operation_display.pack(fill='x', pady=(5, 0))

        # Button frame
        button_frame = tk.Frame(self.root, bg='#2c3e50')
        button_frame.pack(fill='both', expand=True, padx=10, pady=5)

        # Configure grid weights
        for i in range(6):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)

        # Button style configuration
        self.create_buttons(button_frame)

        # History frame
        history_frame = tk.Frame(self.root, bg='#2c3e50')
        history_frame.pack(fill='x', padx=10, pady=5)

        history_label = tk.Label(history_frame, text="History",
                                 font=('Arial', 12, 'bold'), fg='#ecf0f1', bg='#2c3e50')
        history_label.pack(anchor='w')

        self.history_text = scrolledtext.ScrolledText(history_frame, height=4,
                                                      font=('Arial', 9), bg='#ecf0f1',
                                                      fg='#2c3e50', state='disabled')
        self.history_text.pack(fill='x', pady=(5, 0))

        # Clear history button
        clear_history_btn = tk.Button(history_frame, text="Clear History",
                                      command=self.clear_history, bg='#e74c3c',
                                      fg='white', font=('Arial', 9, 'bold'),
                                      relief='flat', cursor='hand2')
        clear_history_btn.pack(pady=(5, 0))

    def create_buttons(self, parent):
        # Button configurations: (text, row, col, colspan, command, color)
        buttons = [
            ('C', 0, 0, 1, self.clear, '#e74c3c'),
            ('±', 0, 1, 1, self.plus_minus, '#95a5a6'),
            ('%', 0, 2, 1, lambda: self.operation_click('%'), '#95a5a6'),
            ('÷', 0, 3, 1, lambda: self.operation_click('/'), '#f39c12'),

            ('7', 1, 0, 1, lambda: self.number_click('7'), '#34495e'),
            ('8', 1, 1, 1, lambda: self.number_click('8'), '#34495e'),
            ('9', 1, 2, 1, lambda: self.number_click('9'), '#34495e'),
            ('×', 1, 3, 1, lambda: self.operation_click('*'), '#f39c12'),

            ('4', 2, 0, 1, lambda: self.number_click('4'), '#34495e'),
            ('5', 2, 1, 1, lambda: self.number_click('5'), '#34495e'),
            ('6', 2, 2, 1, lambda: self.number_click('6'), '#34495e'),
            ('−', 2, 3, 1, lambda: self.operation_click('-'), '#f39c12'),

            ('1', 3, 0, 1, lambda: self.number_click('1'), '#34495e'),
            ('2', 3, 1, 1, lambda: self.number_click('2'), '#34495e'),
            ('3', 3, 2, 1, lambda: self.number_click('3'), '#34495e'),
            ('+', 3, 3, 1, lambda: self.operation_click('+'), '#f39c12'),

            ('π', 4, 0, 1, self.pi_click, '#9b59b6'),
            ('0', 4, 1, 1, lambda: self.number_click('0'), '#34495e'),
            ('.', 4, 2, 1, self.decimal_click, '#34495e'),
            ('=', 4, 3, 1, self.equals_click, '#27ae60'),
        ]

        for text, row, col, colspan, command, color in buttons:
            btn = tk.Button(parent, text=text, command=command,
                            font=('Arial', 14, 'bold'), bg=color, fg='white',
                            relief='flat', cursor='hand2')
            btn.grid(row=row, column=col, columnspan=colspan,
                     sticky='nsew', padx=2, pady=2)

            # Hover effects
            def on_enter(event, btn=btn, original_color=color):
                btn.configure(bg=self.darken_color(original_color))

            def on_leave(event, btn=btn, original_color=color):
                btn.configure(bg=original_color)

            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)

    def darken_color(self, color):
        """Darken a color for hover effect"""
        color_map = {
            '#e74c3c': '#c0392b',
            '#95a5a6': '#7f8c8d',
            '#f39c12': '#d68910',
            '#34495e': '#2c3e50',
            '#9b59b6': '#8e44ad',
            '#27ae60': '#229954'
        }
        return color_map.get(color, color)

    def number_click(self, number):
        if self.new_num:
            self.current = number
            self.new_num = False
        else:
            if self.current == "0":
                self.current = number
            else:
                self.current += number
        self.display_var.set(self.current)

    def decimal_click(self):
        if self.new_num:
            self.current = "0."
            self.new_num = False
        elif "." not in self.current:
            self.current += "."
        self.display_var.set(self.current)

    def operation_click(self, op):
        if not self.new_num:
            self.equals_click()

        self.operation = op
        self.total = float(self.current)
        self.new_num = True

        # Update operation display
        op_symbol = {'*': '×', '/': '÷', '-': '−'}.get(op, op)
        self.operation_var.set(f"{self.format_number(self.total)} {op_symbol}")

    def equals_click(self):
        if self.operation and not self.new_num:
            try:
                current_num = float(self.current)

                # Create calculation string for history
                op_symbol = {'*': '×', '/': '÷', '-': '−'}.get(self.operation, self.operation)
                calc_str = f"{self.format_number(self.total)} {op_symbol} {self.format_number(current_num)}"

                # Perform calculation
                if self.operation == '+':
                    result = self.total + current_num
                elif self.operation == '-':
                    result = self.total - current_num
                elif self.operation == '*':
                    result = self.total * current_num
                elif self.operation == '/':
                    if current_num == 0:
                        messagebox.showerror("Error", "Cannot divide by zero!")
                        return
                    result = self.total / current_num
                elif self.operation == '%':
                    if current_num == 0:
                        messagebox.showerror("Error", "Cannot modulo by zero!")
                        return
                    result = self.total % current_num

                # Update display
                self.current = str(result)
                self.display_var.set(self.format_number(result))

                # Add to history
                history_entry = f"{calc_str} = {self.format_number(result)}"
                self.add_to_history(history_entry)

                self.operation = ""
                self.operation_var.set("")
                self.new_num = True

            except Exception as e:
                messagebox.showerror("Error", f"Calculation error: {str(e)}")
                self.clear()

    def clear(self):
        self.current = "0"
        self.total = 0
        self.operation = ""
        self.new_num = True
        self.display_var.set("0")
        self.operation_var.set("")

    def plus_minus(self):
        if self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
            self.display_var.set(self.current)

    def pi_click(self):
        self.current = str(math.pi)
        self.display_var.set(self.format_number(math.pi))
        self.new_num = True
        self.add_to_history(f"π = {self.format_number(math.pi)}")

    def format_number(self, number):
        """Format number for display"""
        if isinstance(number, float) and number.is_integer():
            return str(int(number))
        elif isinstance(number, float):
            # Remove trailing zeros and unnecessary decimal point
            formatted = f"{number:.10f}".rstrip('0').rstrip('.')
            return formatted if formatted else '0'
        else:
            return str(number)

    def add_to_history(self, entry):
        """Add calculation to history"""
        self.history.append(entry)

        # Keep only last 20 entries
        if len(self.history) > 20:
            self.history = self.history[-20:]

        # Update history display
        self.history_text.config(state='normal')
        self.history_text.delete(1.0, tk.END)
        for item in self.history:
            self.history_text.insert(tk.END, item + "\n")
        self.history_text.config(state='disabled')
        self.history_text.see(tk.END)

    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        self.history_text.config(state='normal')
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state='disabled')


def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()