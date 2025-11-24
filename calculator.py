import tkinter as tk
from tkinter import messagebox, ttk
import math
import speech_recognition as sr
import pyttsx3
import threading

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator Pro - Scientific & Programmer with Voice Control")
        self.root.geometry("650x800")
        self.root.resizable(False, False)
        
        # Voice control setup
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)
        self.voice_enabled = False
        
        self.themes = {
            "Dark": {
                "bg": "#2b2b2b",
                "display_bg": "#1a1a1a",
                "display_fg": "#00ff00",
                "number": "#4a4a4a",
                "operator": "#ff9500",
                "special": "#ff6b35",
                "equals": "#4CAF50",
                "clear": "#f44336"
            },
            "Neon": {
                "bg": "#0a0a0a",
                "display_bg": "#1a001a",
                "display_fg": "#ff00ff",
                "number": "#330033",
                "operator": "#ff00aa",
                "special": "#00ffff",
                "equals": "#00ff00",
                "clear": "#ff0000"
            }
        }
        
        self.current_theme = "Dark"
        self.root.configure(bg=self.themes[self.current_theme]["bg"])
        
        self.create_voice_control_panel()
        self.create_notebook()
        
    def create_voice_control_panel(self):
        voice_frame = tk.Frame(self.root, bg=self.themes[self.current_theme]["bg"], bd=2, relief=tk.RAISED)
        voice_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(voice_frame, text="🎤 Voice Control:", bg=self.themes[self.current_theme]["bg"], 
                fg="white", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=10)
        
        self.voice_button = tk.Button(
            voice_frame,
            text="🎤 Start Listening",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            command=self.toggle_voice_control,
            width=15
        )
        self.voice_button.pack(side=tk.LEFT, padx=5)
        
        self.speak_button = tk.Button(
            voice_frame,
            text="🔊 Speak Result",
            font=("Arial", 11, "bold"),
            bg="#ff9500",
            fg="white",
            command=self.speak_current_result,
            width=15
        )
        self.speak_button.pack(side=tk.LEFT, padx=5)
        
        self.voice_status = tk.Label(
            voice_frame,
            text="Ready",
            bg=self.themes[self.current_theme]["bg"],
            fg="#00ff00",
            font=("Arial", 10, "italic")
        )
        self.voice_status.pack(side=tk.LEFT, padx=10)
    
    def toggle_voice_control(self):
        if not self.voice_enabled:
            self.voice_enabled = True
            self.voice_button.config(text="⏹ Stop Listening", bg="#f44336")
            self.voice_status.config(text="Listening...", fg="#ff0000")
            threading.Thread(target=self.listen_for_commands, daemon=True).start()
        else:
            self.voice_enabled = False
            self.voice_button.config(text="🎤 Start Listening", bg="#4CAF50")
            self.voice_status.config(text="Stopped", fg="#ff9500")
    
    def listen_for_commands(self):
        while self.voice_enabled:
            try:
                with sr.Microphone() as source:
                    self.voice_status.config(text="Listening... Speak now!")
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    
                    self.voice_status.config(text="Processing...")
                    command = self.recognizer.recognize_google(audio).lower()
                    
                    self.voice_status.config(text=f"Heard: {command}")
                    self.process_voice_command(command)
                    
            except sr.WaitTimeoutError:
                self.voice_status.config(text="No speech detected, listening again...")
            except sr.UnknownValueError:
                self.voice_status.config(text="Could not understand, try again")
            except Exception as e:
                self.voice_status.config(text="Error occurred")
                break
    
    def process_voice_command(self, command):
        try:
            # Get current calculator
            current_tab = self.notebook.index(self.notebook.select())
            
            if current_tab == 0:  # Scientific calculator
                calc = self.sci_calc
                
                # Clear command
                if "clear" in command:
                    calc.clear_click()
                    self.speak("Cleared")
                    return
                
                # Basic operations
                if "plus" in command or "add" in command:
                    parts = command.replace("plus", "").replace("add", "").split()
                    numbers = [p for p in parts if p.replace(".", "").isdigit()]
                    if len(numbers) >= 2:
                        result = float(numbers[0]) + float(numbers[1])
                        calc.current = str(result)
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, str(result))
                        self.speak(f"The answer is {result}")
                
                elif "minus" in command or "subtract" in command:
                    parts = command.replace("minus", "").replace("subtract", "").split()
                    numbers = [p for p in parts if p.replace(".", "").replace("-", "").isdigit()]
                    if len(numbers) >= 2:
                        result = float(numbers[0]) - float(numbers[1])
                        calc.current = str(result)
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, str(result))
                        self.speak(f"The answer is {result}")
                
                elif "multiply" in command or "times" in command:
                    parts = command.replace("multiply", "").replace("times", "").split()
                    numbers = [p for p in parts if p.replace(".", "").isdigit()]
                    if len(numbers) >= 2:
                        result = float(numbers[0]) * float(numbers[1])
                        calc.current = str(result)
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, str(result))
                        self.speak(f"The answer is {result}")
                
                elif "divide" in command:
                    parts = command.replace("divide", "").split()
                    numbers = [p for p in parts if p.replace(".", "").isdigit()]
                    if len(numbers) >= 2:
                        result = float(numbers[0]) / float(numbers[1])
                        calc.current = str(result)
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, str(result))
                        self.speak(f"The answer is {result}")
                
                # Scientific operations
                elif "square root" in command:
                    parts = command.replace("square", "").replace("root", "").split()
                    numbers = [p for p in parts if p.replace(".", "").isdigit()]
                    if numbers:
                        calc.current = numbers[0]
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, numbers[0])
                        calc.sqrt_click()
                        self.speak(f"Square root is {calc.current}")
                
                elif "square" in command:
                    parts = command.replace("square", "").split()
                    numbers = [p for p in parts if p.replace(".", "").isdigit()]
                    if numbers:
                        calc.current = numbers[0]
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, numbers[0])
                        calc.square_click()
                        self.speak(f"The square is {calc.current}")
                
                elif "sine" in command or "sin" in command:
                    parts = command.replace("sine", "").replace("sin", "").split()
                    numbers = [p for p in parts if p.replace(".", "").replace("-", "").isdigit()]
                    if numbers:
                        calc.current = numbers[0]
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, numbers[0])
                        calc.trig_click('sin')
                        self.speak(f"Sine is {calc.current}")
                
                elif "cosine" in command or "cos" in command:
                    parts = command.replace("cosine", "").replace("cos", "").split()
                    numbers = [p for p in parts if p.replace(".", "").replace("-", "").isdigit()]
                    if numbers:
                        calc.current = numbers[0]
                        calc.display.delete(0, tk.END)
                        calc.display.insert(0, numbers[0])
                        calc.trig_click('cos')
                        self.speak(f"Cosine is {calc.current}")
                
            elif current_tab == 1:  # Programmer calculator
                calc = self.prog_calc
                
                if "convert" in command and "binary" in command:
                    parts = command.split()
                    numbers = [p for p in parts if p.isdigit()]
                    if numbers:
                        calc.current_value = int(numbers[0])
                        calc.current_base = "BIN"
                        calc.update_displays()
                        binary = bin(calc.current_value)[2:]
                        self.speak(f"{numbers[0]} in binary is {binary}")
                
                elif "convert" in command and "hex" in command:
                    parts = command.split()
                    numbers = [p for p in parts if p.isdigit()]
                    if numbers:
                        calc.current_value = int(numbers[0])
                        calc.current_base = "HEX"
                        calc.update_displays()
                        hexval = hex(calc.current_value)[2:].upper()
                        self.speak(f"{numbers[0]} in hexadecimal is {hexval}")
                
        except Exception as e:
            self.voice_status.config(text=f"Error: {str(e)}")
    
    def speak_current_result(self):
        try:
            current_tab = self.notebook.index(self.notebook.select())
            if current_tab == 0:
                result = self.sci_calc.display.get()
                self.speak(f"The result is {result}")
            else:
                result = self.prog_calc.current_value
                self.speak(f"The value is {result}")
        except:
            pass
    
    def speak(self, text):
        def speak_thread():
            self.engine.say(text)
            self.engine.runAndWait()
        threading.Thread(target=speak_thread, daemon=True).start()
    
    def create_notebook(self):
        style = ttk.Style()
        style.theme_create("custom", parent="alt", settings={
            "TNotebook": {"configure": {"tabmargins": [2, 5, 2, 0]}},
            "TNotebook.Tab": {
                "configure": {"padding": [20, 10], "background": "#4a4a4a", "foreground": "white"},
                "map": {"background": [("selected", "#ff9500")], "foreground": [("selected", "white")]}
            }
        })
        style.theme_use("custom")
        
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.scientific_frame = tk.Frame(self.notebook, bg=self.themes[self.current_theme]["bg"])
        self.programmer_frame = tk.Frame(self.notebook, bg=self.themes[self.current_theme]["bg"])
        
        self.notebook.add(self.scientific_frame, text="Scientific")
        self.notebook.add(self.programmer_frame, text="Programmer")
        
        self.create_scientific_calculator()
        self.create_programmer_calculator()
    
    def create_scientific_calculator(self):
        self.sci_calc = ScientificCalculator(self.scientific_frame, self.themes[self.current_theme])
    
    def create_programmer_calculator(self):
        self.prog_calc = ProgrammerCalculator(self.programmer_frame, self.themes[self.current_theme])

class ScientificCalculator:
    def __init__(self, parent, theme):
        self.parent = parent
        self.theme = theme
        
        self.current = ""
        self.total = 0
        self.operation = None
        self.new_number = True
        self.history = []
        
        self.create_display()
        self.create_buttons()
        self.create_history_panel()
    
    def create_display(self):
        display_frame = tk.Frame(self.parent, bg=self.theme["bg"])
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.display = tk.Entry(
            display_frame,
            font=("Arial", 28, "bold"),
            justify="right",
            bd=10,
            bg=self.theme["display_bg"],
            fg=self.theme["display_fg"]
        )
        self.display.pack(fill=tk.BOTH, expand=True)
        self.display.insert(0, "0")
        
        copy_btn = tk.Button(
            display_frame,
            text="Copy",
            font=("Arial", 10),
            command=self.copy_result,
            bg=self.theme["special"],
            fg="white"
        )
        copy_btn.pack(side=tk.RIGHT, padx=5, pady=5)
    
    def create_buttons(self):
        button_frame = tk.Frame(self.parent, bg=self.theme["bg"])
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        buttons = [
            ['sin', 'cos', 'tan', 'log', 'C'],
            ['√', 'x²', '^', '%', '←'],
            ['7', '8', '9', '/', '('],
            ['4', '5', '6', '*', ')'],
            ['1', '2', '3', '-', 'π'],
            ['0', '.', '=', '+', '+/-']
        ]
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '=':
                    color = self.theme["equals"]
                elif text == 'C':
                    color = self.theme["clear"]
                elif text in ['+', '-', '*', '/', '^']:
                    color = self.theme["operator"]
                elif text in ['sin', 'cos', 'tan', 'log', '√', 'x²', '%', '←', '(', ')', 'π', '+/-']:
                    color = self.theme["special"]
                else:
                    color = self.theme["number"]
                
                btn = tk.Button(
                    button_frame,
                    text=text,
                    font=("Arial", 14, "bold"),
                    bg=color,
                    fg="white",
                    command=lambda x=text: self.button_click(x)
                )
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        for i in range(6):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(5):
            button_frame.grid_columnconfigure(i, weight=1)
    
    def create_history_panel(self):
        history_frame = tk.LabelFrame(
            self.parent,
            text="History",
            bg=self.theme["bg"],
            fg="white",
            font=("Arial", 10, "bold")
        )
        history_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.history_listbox = tk.Listbox(
            history_frame,
            height=4,
            bg=self.theme["display_bg"],
            fg=self.theme["display_fg"],
            font=("Arial", 10)
        )
        self.history_listbox.pack(fill=tk.BOTH, expand=True)
    
    def button_click(self, value):
        if value == 'π':
            self.current = str(math.pi)
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current)
            self.new_number = True
        elif value.isdigit() or value == '.':
            self.number_click(value)
        elif value in ['+', '-', '*', '/', '^']:
            self.operator_click(value)
        elif value == '=':
            self.equals_click()
        elif value == 'C':
            self.clear_click()
        elif value == '←':
            self.backspace_click()
        elif value == '√':
            self.sqrt_click()
        elif value == 'x²':
            self.square_click()
        elif value == '%':
            self.percent_click()
        elif value == 'sin':
            self.trig_click('sin')
        elif value == 'cos':
            self.trig_click('cos')
        elif value == 'tan':
            self.trig_click('tan')
        elif value == 'log':
            self.log_click()
        elif value == '+/-':
            self.negate_click()
    
    def number_click(self, number):
        if self.new_number:
            self.current = number
            self.new_number = False
        else:
            if number == '.' and '.' in self.current:
                return
            self.current += number
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current)
    
    def operator_click(self, operator):
        if self.current:
            try:
                self.total = float(self.current)
                self.operation = operator
                self.new_number = True
            except:
                pass
    
    def equals_click(self):
        if self.operation and self.current:
            try:
                current_num = float(self.current)
                old_total = self.total
                
                if self.operation == '+':
                    result = self.total + current_num
                elif self.operation == '-':
                    result = self.total - current_num
                elif self.operation == '*':
                    result = self.total * current_num
                elif self.operation == '/':
                    if current_num == 0:
                        messagebox.showerror("Error", "Division by zero!")
                        return
                    result = self.total / current_num
                elif self.operation == '^':
                    result = self.total ** current_num
                
                calc_str = f"{old_total} {self.operation} {current_num} = {result}"
                self.history_listbox.insert(tk.END, calc_str)
                self.display_result(result)
            except:
                pass
    
    def display_result(self, result):
        self.display.delete(0, tk.END)
        if result == int(result):
            self.display.insert(0, str(int(result)))
            self.current = str(int(result))
        else:
            self.display.insert(0, str(round(result, 8)))
            self.current = str(round(result, 8))
        self.operation = None
        self.new_number = True
    
    def clear_click(self):
        self.current = ""
        self.total = 0
        self.operation = None
        self.new_number = True
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")
    
    def backspace_click(self):
        if self.current:
            self.current = self.current[:-1]
            if not self.current:
                self.current = "0"
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current)
    
    def sqrt_click(self):
        if self.current:
            try:
                num = float(self.current)
                result = math.sqrt(num)
                self.history_listbox.insert(tk.END, f"√{num} = {result}")
                self.display_result(result)
            except:
                pass
    
    def square_click(self):
        if self.current:
            try:
                num = float(self.current)
                result = num ** 2
                self.history_listbox.insert(tk.END, f"{num}² = {result}")
                self.display_result(result)
            except:
                pass
    
    def percent_click(self):
        if self.current:
            try:
                num = float(self.current)
                result = num / 100
                self.history_listbox.insert(tk.END, f"{num}% = {result}")
                self.display_result(result)
            except:
                pass
    
    def trig_click(self, func):
        if self.current:
            try:
                num = float(self.current)
                if func == 'sin':
                    result = math.sin(math.radians(num))
                elif func == 'cos':
                    result = math.cos(math.radians(num))
                elif func == 'tan':
                    result = math.tan(math.radians(num))
                self.history_listbox.insert(tk.END, f"{func}({num}°) = {result}")
                self.display_result(result)
            except:
                pass
    
    def log_click(self):
        if self.current:
            try:
                num = float(self.current)
                result = math.log10(num)
                self.history_listbox.insert(tk.END, f"log({num}) = {result}")
                self.display_result(result)
            except:
                pass
    
    def negate_click(self):
        if self.current and self.current != "0":
            if self.current.startswith("-"):
                self.current = self.current[1:]
            else:
                self.current = "-" + self.current
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current)
    
    def copy_result(self):
        try:
            import pyperclip
            pyperclip.copy(self.display.get())
            messagebox.showinfo("Copied", "Result copied!")
        except:
            self.parent.clipboard_clear()
            self.parent.clipboard_append(self.display.get())

class ProgrammerCalculator:
    def __init__(self, parent, theme):
        self.parent = parent
        self.theme = theme
        self.current_value = 0
        self.current_base = "DEC"
        
        self.create_displays()
        self.create_buttons()
        self.update_displays()
    
    def create_displays(self):
        display_frame = tk.Frame(self.parent, bg=self.theme["bg"])
        display_frame.pack(fill=tk.X, padx=10, pady=10)
        
        bases = [("HEX", "#ff6b35"), ("DEC", "#4CAF50"), ("OCT", "#ff9500"), ("BIN", "#00bcd4")]
        self.displays = {}
        
        for base, color in bases:
            frame = tk.Frame(display_frame, bg=self.theme["bg"])
            frame.pack(fill=tk.X, pady=2)
            
            label = tk.Label(frame, text=base, bg=color, fg="white", font=("Arial", 12, "bold"), width=5)
            label.pack(side=tk.LEFT, padx=5)
            
            entry = tk.Entry(frame, font=("Arial", 14), justify="right", bg=self.theme["display_bg"], 
                           fg=self.theme["display_fg"], state="readonly")
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
            self.displays[base] = entry
    
    def create_buttons(self):
        button_frame = tk.Frame(self.parent, bg=self.theme["bg"])
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        buttons = [
            ['A', 'B', 'C', 'D', 'E', 'F'],
            ['7', '8', '9', 'AND', 'OR', 'XOR'],
            ['4', '5', '6', '<<', '>>', 'NOT'],
            ['1', '2', '3', 'C', '←', '='],
            ['0', 'DEC', 'HEX', 'OCT', 'BIN', '+']
        ]
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text in ['C']:
                    color = self.theme["clear"]
                elif text in ['AND', 'OR', 'XOR', 'NOT', '<<', '>>']:
                    color = self.theme["special"]
                elif text in ['DEC', 'HEX', 'OCT', 'BIN']:
                    color = self.theme["operator"]
                elif text in ['=', '+']:
                    color = self.theme["equals"]
                else:
                    color = self.theme["number"]
                
                btn = tk.Button(
                    button_frame,
                    text=text,
                    font=("Arial", 12, "bold"),
                    bg=color,
                    fg="white",
                    command=lambda x=text: self.button_click(x)
                )
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(6):
            button_frame.grid_columnconfigure(i, weight=1)
    
    def button_click(self, value):
        if value in ['DEC', 'HEX', 'OCT', 'BIN']:
            self.current_base = value
            self.update_displays()
        elif value == 'C':
            self.current_value = 0
            self.update_displays()
        elif value == '←':
            self.current_value = self.current_value // 10
            self.update_displays()
        elif value.isdigit() or value in ['A', 'B', 'C', 'D', 'E', 'F']:
            self.add_digit(value)
        elif value in ['AND', 'OR', 'XOR', 'NOT', '<<', '>>']:
            self.bitwise_operation(value)
        elif value == '+':
            messagebox.showinfo("Info", "Binary operations coming soon!")
    
    def add_digit(self, digit):
        if self.current_base == "DEC":
            if digit.isdigit():
                self.current_value = self.current_value * 10 + int(digit)
        elif self.current_base == "HEX":
            hex_val = int(digit, 16) if digit in '0123456789ABCDEF' else 0
            self.current_value = self.current_value * 16 + hex_val
        elif self.current_base == "OCT":
            if digit in '01234567':
                self.current_value = self.current_value * 8 + int(digit)
        elif self.current_base == "BIN":
            if digit in '01':
                self.current_value = self.current_value * 2 + int(digit)
        self.update_displays()
    
    def bitwise_operation(self, op):
        try:
            if op == 'NOT':
                self.current_value = ~self.current_value & 0xFFFFFFFF
            elif op == '<<':
                self.current_value = (self.current_value << 1) & 0xFFFFFFFF
            elif op == '>>':
                self.current_value = self.current_value >> 1
            self.update_displays()
        except:
            messagebox.showerror("Error", "Invalid operation")
    
    def update_displays(self):
        val = self.current_value
        
        self.displays["DEC"].config(state="normal")
        self.displays["DEC"].delete(0, tk.END)
        self.displays["DEC"].insert(0, str(val))
        self.displays["DEC"].config(state="readonly")
        
        self.displays["HEX"].config(state="normal")
        self.displays["HEX"].delete(0, tk.END)
        self.displays["HEX"].insert(0, hex(val)[2:].upper())
        self.displays["HEX"].config(state="readonly")
        
        self.displays["OCT"].config(state="normal")
        self.displays["OCT"].delete(0, tk.END)
        self.displays["OCT"].insert(0, oct(val)[2:])
        self.displays["OCT"].config(state="readonly")
        
        self.displays["BIN"].config(state="normal")
        self.displays["BIN"].delete(0, tk.END)
        self.displays["BIN"].insert(0, bin(val)[2:])
        self.displays["BIN"].config(state="readonly")

def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()