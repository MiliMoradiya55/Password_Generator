#python creative_password_generator.py#RUN THE CODE


import tkinter as tk
from tkinter import messagebox
import random
import string

class CreativePasswordGenerator:
    """
    A Tkinter application for generating strong, customized passwords.
    Features: Dark theme, adjustable length, inclusion of uppercase, 
    lowercase, numbers, and symbols, and a copy-to-clipboard function.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Creative Password Generator")
        self.root.geometry("650x620") # Increased height to accommodate strength meter
        # Allow vertical resizing slightly for better UI scaling
        self.root.resizable(False, True) 
        self.root.configure(bg="#1a1a2e")
        
        # --- Theme Colors ---
        self.bg_color = "#1a1a2e"
        self.card_color = "#16213e"
        self.button_color = "#533483"
        self.button_hover = "#7b2cbf"
        self.text_color = "#eee"
        self.result_color = "#00d9ff"
        
        # --- Tkinter Variables ---
        self.password_var = tk.StringVar() # Holds the generated password text
        self.length_var = tk.IntVar(value=12) # Holds the desired password length
        
        # New variables for strength display
        self.strength_var = tk.StringVar(value="Strength: Not Generated")
        self.suggestion_var = tk.StringVar(value="Click 'Generate Password' to check strength.")
        
        # Checkbox variables
        self.include_upper = tk.BooleanVar(value=True)
        self.include_lower = tk.BooleanVar(value=True)
        self.include_numbers = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=False)

        self._create_widgets()
    
    def _create_widgets(self):
        # Title
        title = tk.Label(self.root, text="✨ Creative Password Generator ✨", 
                         font=("Helvetica", 22, "bold"), fg=self.result_color, bg=self.bg_color)
        title.pack(pady=20)
        
        # --- 1. Password Length Input Frame ---
        input_frame = tk.Frame(self.root, bg=self.card_color, bd=2, relief=tk.RIDGE)
        input_frame.pack(pady=10, padx=40, fill='x')
        
        tk.Label(input_frame, text="Password Length:", font=("Helvetica", 14, "bold"), 
                 bg=self.card_color, fg=self.text_color).grid(row=0, column=0, padx=15, pady=15, sticky='w')
        
        self.length_entry = tk.Entry(input_frame, textvariable=self.length_var, font=("Helvetica", 14), width=10, bd=2)
        self.length_entry.grid(row=0, column=1, padx=15, pady=15, sticky='e')
        
        input_frame.grid_columnconfigure(0, weight=1)
        
        # --- 2. Checkbox Options Frame ---
        options_frame = tk.Frame(self.root, bg=self.card_color, bd=2, relief=tk.RIDGE)
        options_frame.pack(pady=10, padx=40, fill='x')
        
        tk.Label(options_frame, text="Include Characters:", font=("Helvetica", 15, "bold"),
                 bg=self.card_color, fg=self.result_color).pack(anchor='w', padx=15, pady=10)
        
        # Style variables for larger checkboxes
        CHECK_FONT = ("Helvetica", 16) 
        CHECK_PADY = 8 
        
        # Function to create standardized, large checkbuttons
        def create_checkbutton(text, variable):
            tk.Checkbutton(options_frame, text=text, variable=variable,
                            font=CHECK_FONT, bg=self.card_color, fg=self.text_color,
                            selectcolor=self.result_color, activebackground=self.card_color,
                            activeforeground=self.text_color, bd=0, relief=tk.FLAT).pack(anchor='w', padx=20, pady=CHECK_PADY)

        create_checkbutton("Uppercase (A-Z)", self.include_upper)
        create_checkbutton("Lowercase (a-z)", self.include_lower)
        create_checkbutton("Numbers (0-9)", self.include_numbers)
        create_checkbutton("Symbols (!@#$%)", self.include_symbols)

        # --- 3. Generate Button ---
        generate_btn = tk.Button(self.root, text="🔑 Generate Password", font=("Helvetica", 15, "bold"), 
                                 bg=self.button_color, fg="white", bd=0, relief=tk.RAISED, 
                                 cursor="hand2", command=self.generate_password, height=1, width=20)
        generate_btn.pack(pady=20)
        generate_btn.bind("<Enter>", lambda e: generate_btn.config(bg=self.button_hover))
        generate_btn.bind("<Leave>", lambda e: generate_btn.config(bg=self.button_color))
        
        # --- 4. Result Frame (Display Box and Strength Meter) ---
        self.result_frame = tk.Frame(self.root, bg=self.card_color, bd=2, relief=tk.SUNKEN)
        self.result_frame.pack(pady=20, padx=40, fill='x')
        
        tk.Label(self.result_frame, text="Generated Password:", font=("Helvetica", 14, "bold"), 
                 bg=self.card_color, fg=self.text_color).pack(pady=10)
        
        # Password entry field (linked to StringVar, set to read-only)
        self.password_entry = tk.Entry(self.result_frame, font=("Courier", 16, "bold"), 
                                       textvariable=self.password_var, 
                                       bg="#1b1b3a", fg=self.result_color, bd=2, justify="center",
                                       state='readonly') 
        self.password_entry.pack(pady=10, padx=20, fill='x', ipady=8)
        
        # Strength Label
        self.strength_label = tk.Label(self.result_frame, textvariable=self.strength_var, 
                                       font=("Helvetica", 13, "bold"), bg=self.card_color, fg=self.text_color)
        self.strength_label.pack(pady=(10, 5), padx=20)

        # Suggestion Label
        self.suggestion_label = tk.Label(self.result_frame, textvariable=self.suggestion_var, 
                                       font=("Helvetica", 11), bg=self.card_color, fg="#aaa", wraplength=500)
        self.suggestion_label.pack(pady=(0, 15), padx=20)
        
        # --- 5. Copy Button ---
        copy_btn = tk.Button(self.root, text="📋 Copy to Clipboard", font=("Helvetica", 13, "bold"), 
                             bg=self.button_color, fg="white", bd=0, relief=tk.RAISED, cursor="hand2", 
                             command=self.copy_password, width=20)
        copy_btn.pack(pady=10)
        copy_btn.bind("<Enter>", lambda e: copy_btn.config(bg=self.button_hover))
        copy_btn.bind("<Leave>", lambda e: copy_btn.config(bg=self.button_color))
    
    def generate_password(self):
        """Generates the password based on user selections and updates strength."""
        try:
            length = self.length_var.get()
            if length <= 0:
                messagebox.showerror("❌ Error", "Length must be greater than $0$!")
                return
        except tk.TclError:
            messagebox.showerror("❌ Error", "Please enter a valid number for length!")
            return
        
        # 1. Collect all possible characters based on selected checkboxes
        characters = ""
        is_upper = self.include_upper.get()
        is_lower = self.include_lower.get()
        is_numbers = self.include_numbers.get()
        is_symbols = self.include_symbols.get()

        if is_upper:
            characters += string.ascii_uppercase
        if is_lower:
            characters += string.ascii_lowercase
        if is_numbers:
            characters += string.digits
        if is_symbols:
            characters += string.punctuation
        
        if not characters:
            messagebox.showerror("❌ Error", "Select at least one character type!")
            return
        
        # 2. Ensure at least one of each selected type is present (for max strength)
        password_list = []
        
        if is_upper:
            password_list.append(random.choice(string.ascii_uppercase))
        if is_lower:
            password_list.append(random.choice(string.ascii_lowercase))
        if is_numbers:
            password_list.append(random.choice(string.digits))
        if is_symbols:
            password_list.append(random.choice(string.punctuation))
        
        # 3. Fill the rest of the password length
        remaining_length = length - len(password_list)
        
        if remaining_length < 0:
            password = password_list[:length]
        else:
            password_list += random.choices(characters, k=remaining_length)
            password = password_list
            
        # 4. Shuffle the final list to ensure true randomness
        random.shuffle(password)
        
        # 5. Display the result using StringVar.
        final_password = ''.join(password)
        self.password_var.set(final_password) 

        # 6. Check and display strength
        self._update_strength_display(length, is_upper, is_lower, is_numbers, is_symbols)
        
    
    def _update_strength_display(self, length, is_upper, is_lower, is_numbers, is_symbols):
        """Calculates strength and updates the GUI labels."""
        criteria_met = sum([is_upper, is_lower, is_numbers, is_symbols])
        
        strength = "Weak"
        color = "#ff4d4d" # Red
        suggestion = "Suggestion: Increase length to $\geq 8$ and use more character types."

        # Medium strength criteria
        if length >= 8 and criteria_met >= 3:
            strength = "Medium"
            color = "#ffd700" # Yellow/Gold
            suggestion = f"Suggestion: Current length is {length}. Aim for $\geq 12$ and include all $4$ character types for Strong."
        
        # Strong strength criteria
        if length >= 12 and criteria_met == 4:
            strength = "Strong"
            color = "#39e75f" # Green
            suggestion = "Suggestion: Great! This is a robust password."

        # Update GUI elements
        self.strength_var.set(f"Strength: {strength}")
        self.strength_label.config(fg=color)
        self.suggestion_var.set(suggestion)
    
    def copy_password(self):
        """Copies the currently displayed password to the system clipboard."""
        # Retrieve password from the StringVar via the Entry widget
        password = self.password_entry.get() 
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("✅ Copied", "Password copied to clipboard!")
        else:
            messagebox.showwarning("⚠️ Warning", "No password to copy!")

if __name__ == "__main__":
    root = tk.Tk()
    app = CreativePasswordGenerator(root)
    root.mainloop() 