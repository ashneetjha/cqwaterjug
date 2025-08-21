import tkinter as tk
from tkinter import ttk, messagebox
import math

class WaterJugGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Jug Puzzle Solver")
        self.root.geometry("800x600")
        self.root.configure(bg='#2c1810')
        
        # Initialize variables
        self.jug_a_capacity = tk.IntVar()
        self.jug_b_capacity = tk.IntVar()
        self.jug_a_current = tk.IntVar()
        self.jug_b_current = tk.IntVar()
        self.jug_a_target = tk.IntVar()
        self.jug_b_target = tk.IntVar()
        
        # Current state
        self.current_a = 0
        self.current_b = 0
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="WATER JUG PUZZLE", 
            font=("Arial", 24, "bold"),
            bg='#2c1810',
            fg='#d4af37'
        )
        title_label.pack(pady=20)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg='#2c1810')
        input_frame.pack(pady=20)
        
        # Jug A inputs
        jug_a_frame = tk.LabelFrame(input_frame, text="Jug A", bg='#3d2618', fg='#d4af37', font=("Arial", 12, "bold"), relief='raised', bd=2)
        jug_a_frame.grid(row=0, column=0, padx=20, pady=10)
        
        tk.Label(jug_a_frame, text="Capacity:", bg='#3d2618', fg='#d4af37').grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(jug_a_frame, textvariable=self.jug_a_capacity, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(jug_a_frame, text="Initial:", bg='#3d2618', fg='#ffffff').grid(row=1, column=0, padx=5, pady=5)
        tk.Entry(jug_a_frame, textvariable=self.jug_a_current, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(jug_a_frame, text="Target:", bg='#3d2618', fg='#ffffff').grid(row=2, column=0, padx=5, pady=5)
        tk.Entry(jug_a_frame, textvariable=self.jug_a_target, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=2, column=1, padx=5, pady=5)
        
        # Jug B inputs
        jug_b_frame = tk.LabelFrame(input_frame, text="Jug B", bg='#3d2618', fg='#d4af37', font=("Arial", 12, "bold"), relief='raised', bd=2)
        jug_b_frame.grid(row=0, column=1, padx=20, pady=10)
        
        tk.Label(jug_b_frame, text="Capacity:", bg='#3d2618', fg='#d4af37').grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(jug_b_frame, textvariable=self.jug_b_capacity, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(jug_b_frame, text="Initial:", bg='#3d2618', fg='#ffffff').grid(row=1, column=0, padx=5, pady=5)
        tk.Entry(jug_b_frame, textvariable=self.jug_b_current, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(jug_b_frame, text="Target:", bg='#3d2618', fg='#ffffff').grid(row=2, column=0, padx=5, pady=5)
        tk.Entry(jug_b_frame, textvariable=self.jug_b_target, width=10, bg='#5d3a1a', fg='#ffffff', insertbackground='#d4af37', relief='sunken', bd=2).grid(row=2, column=1, padx=5, pady=5)
        
        # Start button
        start_btn = tk.Button(
            input_frame, 
            text="Start Puzzle", 
            command=self.start_puzzle,
            bg='#8b4513',
            fg='#ffffff',
            font=("Arial", 12, "bold"),
            relief='raised',
            bd=2,
            padx=20,
            pady=10
        )
        start_btn.grid(row=1, column=0, columnspan=2, pady=20)
        
        # Game Frame (initially hidden)
        self.game_frame = tk.Frame(self.root, bg='#2c1810')
        
        # Visual representation of jugs
        self.canvas = tk.Canvas(self.game_frame, width=400, height=300, bg='#3d2618', relief='raised', bd=2)
        self.canvas.pack(pady=20)
        
        # Current state display
        state_frame = tk.Frame(self.game_frame, bg='#2c1810')
        state_frame.pack(pady=10)
        
        self.state_label = tk.Label(
            state_frame, 
            text="Current State: Jug A: 0, Jug B: 0", 
            font=("Arial", 14, "bold"),
            bg='#2c1810',
            fg='#d4af37'
        )
        self.state_label.pack()
        
        # Operations frame
        ops_frame = tk.LabelFrame(self.game_frame, text="Available Operations", bg='#3d2618', fg='#d4af37', font=("Arial", 12, "bold"), relief='raised', bd=2)
        ops_frame.pack(pady=20)
        
        # Operation buttons
        operations = [
            ("Fill Jug A", self.fill_a),
            ("Fill Jug B", self.fill_b),
            ("Empty Jug A", self.empty_a),
            ("Empty Jug B", self.empty_b),
            ("Pour A → B", self.pour_a_to_b),
            ("Pour B → A", self.pour_b_to_a),
            ("Pour All A → B", self.pour_all_a_to_b),
            ("Pour All B → A", self.pour_all_b_to_a)
        ]
        
        for i, (text, command) in enumerate(operations):
            btn = tk.Button(
                ops_frame, 
                text=text, 
                command=command,
                bg='#8b4513',
                fg='#ffffff',
                font=("Arial", 10),
                relief='raised',
                bd=2,
                padx=15,
                pady=5
            )
            btn.grid(row=i//2, column=i%2, padx=10, pady=5, sticky='ew')
        
        # Reset button
        reset_btn = tk.Button(
            self.game_frame, 
            text="Reset Puzzle", 
            command=self.reset_puzzle,
            bg='#a0522d',
            fg='#ffffff',
            font=("Arial", 12, "bold"),
            relief='raised',
            bd=2,
            padx=20,
            pady=10
        )
        reset_btn.pack(pady=20)
        
        # Set default values
        self.jug_a_capacity.set(5)
        self.jug_b_capacity.set(3)
        self.jug_a_current.set(0)
        self.jug_b_current.set(0)
        self.jug_a_target.set(4)
        self.jug_b_target.set(0)
        
    def start_puzzle(self):
        try:
            # Validate inputs
            if (self.jug_a_capacity.get() <= 0 or self.jug_b_capacity.get() <= 0):
                messagebox.showerror("Error", "Jug capacities must be positive!")
                return
                
            if (self.jug_a_current.get() < 0 or self.jug_b_current.get() < 0):
                messagebox.showerror("Error", "Initial water amounts cannot be negative!")
                return
                
            if (self.jug_a_current.get() > self.jug_a_capacity.get() or 
                self.jug_b_current.get() > self.jug_b_capacity.get()):
                messagebox.showerror("Error", "Initial water amounts cannot exceed capacities!")
                return
                
            # Hide input frame and show game frame
            for widget in self.root.winfo_children():
                if widget != self.game_frame:
                    widget.pack_forget()
            
            self.game_frame.pack()
            
            # Set initial state
            self.current_a = self.jug_a_current.get()
            self.current_b = self.jug_b_current.get()
            
            self.update_display()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
    
    def update_display(self):
        # Update state label
        self.state_label.config(text=f"Current State: Jug A: {self.current_a}, Jug B: {self.current_b}")
        
        # Clear canvas
        self.canvas.delete("all")
        
        # Draw jugs
        self.draw_jug(50, 50, 80, 200, self.current_a, self.jug_a_capacity.get(), "Jug A")
        self.draw_jug(300, 50, 80, 200, self.current_b, self.jug_b_capacity.get(), "Jug B")
        
        # Check if target reached
        if self.current_a == self.jug_a_target.get() and self.current_b == self.jug_b_target.get():
            messagebox.showinfo("Congratulations!", "You nailed it like a pro!")
    
    def draw_jug(self, x, y, width, height, current, capacity, label):
        # Jug outline
        self.canvas.create_rectangle(x, y, x + width, y + height, outline='#d4af37', width=3)
        
        # Water level
        if current > 0:
            water_height = int((current / capacity) * height)
            water_y = y + height - water_height
            self.canvas.create_rectangle(x, water_y, x + width, y + height, 
                                      fill='#4682b4', outline='#2f4f4f')
        
        # Capacity markers
        for i in range(1, capacity + 1):
            marker_y = y + height - int((i / capacity) * height)
            self.canvas.create_line(x - 5, marker_y, x, marker_y, fill='#d4af37', width=1)
            self.canvas.create_text(x - 25, marker_y, text=str(i), font=("Arial", 8), fill='#d4af37')
        
        # Label
        self.canvas.create_text(x + width//2, y + height + 20, text=label, font=("Arial", 12, "bold"), fill='#d4af37')
        
        # Current amount
        self.canvas.create_text(x + width//2, y - 20, text=f"{current}/{capacity}", 
                              font=("Arial", 14, "bold"), fill='#d4af37')
    
    def fill_a(self):
        self.current_a = self.jug_a_capacity.get()
        self.update_display()
    
    def fill_b(self):
        self.current_b = self.jug_b_capacity.get()
        self.update_display()
    
    def empty_a(self):
        self.current_a = 0
        self.update_display()
    
    def empty_b(self):
        self.current_b = 0
        self.update_display()
    
    def pour_a_to_b(self):
        space_in_b = self.jug_b_capacity.get() - self.current_b
        if space_in_b >= self.current_a:
            self.current_b += self.current_a
            self.current_a = 0
        else:
            self.current_a -= space_in_b
            self.current_b = self.jug_b_capacity.get()
        self.update_display()
    
    def pour_b_to_a(self):
        space_in_a = self.jug_a_capacity.get() - self.current_a
        if space_in_a >= self.current_b:
            self.current_a += self.current_b
            self.current_b = 0
        else:
            self.current_b -= space_in_a
            self.current_a = self.jug_a_capacity.get()
        self.update_display()
    
    def pour_all_a_to_b(self):
        self.current_b += self.current_a
        if self.current_b > self.jug_b_capacity.get():
            self.current_b = self.jug_b_capacity.get()
        self.current_a = 0
        self.update_display()
    
    def pour_all_b_to_a(self):
        self.current_a += self.current_b
        if self.current_a > self.jug_a_capacity.get():
            self.current_a = self.jug_a_capacity.get()
        self.current_b = 0
        self.update_display()
    
    def reset_puzzle(self):
        # Show input frame again
        self.game_frame.pack_forget()
        self.setup_ui()

def main():
    root = tk.Tk()
    app = WaterJugGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main() 