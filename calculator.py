import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#263238")
        
        # Display variable
        self.expression = ""
        
        # Display screen
        self.display = tk.Entry(
            self.root,
            font=("Helvetica", 24, "bold"),
            borderwidth=2,
            relief=tk.SOLID,
            bg="#37474f",
            fg="#00ff00",
            justify=tk.RIGHT,
            state=tk.DISABLED
        )
        self.display.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#263238")
        buttons_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Button layout
        buttons_layout = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["C", "←", "%", "√"]
        ]
        
        # Button colors
        self.operator_color = "#ff6f00"
        self.number_color = "#546e7a"
        self.equals_color = "#2ecc71"
        self.clear_color = "#e74c3c"
        
        # Create buttons
        for row in buttons_layout:
            row_frame = tk.Frame(buttons_frame, bg="#263238")
            row_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            
            for button_text in row:
                self.create_button(row_frame, button_text)
    
    def create_button(self, parent, text):
        # Determine button color
        if text in ["+", "-", "*", "/", "%", "√"]:
            bg_color = self.operator_color
        elif text == "=":
            bg_color = self.equals_color
        elif text == "C":
            bg_color = self.clear_color
        elif text == "←":
            bg_color = "#ff9800"
        else:
            bg_color = self.number_color
        
        # Create button
        btn = tk.Button(
            parent,
            text=text,
            font=("Helvetica", 18, "bold"),
            bg=bg_color,
            fg="white",
            relief=tk.RAISED,
            borderwidth=2,
            command=lambda: self.on_button_click(text)
        )
        btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
    
    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
        elif char == "←":
            self.expression = self.expression[:-1]
        elif char == "=":
            self.calculate()
            return
        elif char == "√":
            try:
                result = float(self.expression) ** 0.5
                self.expression = str(result)
            except:
                messagebox.showerror("Error", "Invalid input for square root")
                self.expression = ""
        else:
            self.expression += str(char)
        
        self.update_display()
    
    def update_display(self):
        self.display.config(state=tk.NORMAL)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression if self.expression else "0")
        self.display.config(state=tk.DISABLED)
    
    def calculate(self):
        try:
            result = eval(self.expression)
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.expression = ""
        except:
            messagebox.showerror("Error", "Invalid expression")
            self.expression = ""
        
        self.update_display()

if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
