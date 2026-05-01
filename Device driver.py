import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import time
import threading

class PrinterDriverSim:
    def __init__(self, root):
        self.root = root
        self.root.title("OS Interface: Printer Device Driver Simulator")
        self.root.geometry("1000x700")
        self.root.configure(bg="#2c3e50")

        # Simulation Data
        self.spooler_queue = []
        self.logs = []
        self.is_printing = False

        self.setup_ui()

    def setup_ui(self):
        # Header
        header = tk.Label(self.root, text="PRINTER DRIVER ARCHITECTURE SIMULATOR", 
                         font=("Helvetica", 18, "bold"), fg="#ecf0f1", bg="#2c3e50", pady=20)
        header.pack()

        # Main Layout Frames
        self.top_frame = tk.Frame(self.root, bg="#2c3e50")
        self.top_frame.pack(fill="x", padx=20)

        self.bottom_frame = tk.Frame(self.root, bg="#2c3e50")
        self.bottom_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Inputs
        tk.Label(self.top_frame, text="Document Name:", fg="white", bg="#2c3e50").grid(row=0, column=0, sticky="w")
        self.doc_entry = tk.Entry(self.top_frame, width=30)
        self.doc_entry.grid(row=0, column=1, padx=10)

        tk.Label(self.top_frame, text="Format:", fg="white", bg="#2c3e50").grid(row=0, column=2, sticky="w")
        self.format_var = tk.StringVar(value="GDI (Windows)")
        self.format_menu = ttk.Combobox(self.top_frame, textvariable=self.format_var, values=["GDI (Windows)", "PostScript", "PDF Raw"])
        self.format_menu.grid(row=0, column=3, padx=10)

        self.add_btn = tk.Button(self.top_frame, text="Send to Spooler", command=self.add_to_spooler, 
                                 bg="#27ae60", fg="white", font=("Arial", 10, "bold"), padx=10)
        self.add_btn.grid(row=0, column=4, padx=10)

        # Matplotlib Visualization
        self.fig, self.ax = plt.subplots(figsize=(5, 3), facecolor="#ecf0f1")
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.bottom_frame)
        self.canvas.get_tk_widget().pack(side="left", fill="both", expand=True)

        # Log Terminal
        self.log_box = tk.Text(self.bottom_frame, width=40, bg="#1e1e1e", fg="#00ff00", font=("Consolas", 9))
        self.log_box.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        self.update_chart()

    def log(self, message):
        self.log_box.insert(tk.END, f"> {message}\n")
        self.log_box.see(tk.END)

    def add_to_spooler(self):
        doc = self.doc_entry.get()
        if not doc:
            messagebox.showwarning("Input Error", "Please enter a document name.")
            return
        
        job = {"name": doc, "size": random.randint(20, 100), "format": self.format_var.get()}
        self.spooler_queue.append(job)
        self.log(f"OS Spooler: Received {doc} ({job['format']})")
        self.update_chart()
        self.doc_entry.delete(0, tk.END)

        if not self.is_printing:
            threading.Thread(target=self.process_driver_logic, daemon=True).start()

    def process_driver_logic(self):
        self.is_printing = True
        while self.spooler_queue:
            job = self.spooler_queue[0]
            
            # 1. Translation Stage (User Mode)
            self.log(f"DRIVER: Translating {job['format']} to PCL language...")
            time.sleep(1.5)
            
            # 2. Kernel Mode / I/O Transfer
            self.log(f"KERNEL: Sending data to Port USB001...")
            for i in range(0, 101, 20):
                time.sleep(0.5)
                self.log(f"I/O STATUS: Printing {job['name']} - {i}% complete")
            
            # 3. Cleanup
            self.log(f"SUCCESS: {job['name']} printed successfully.")
            self.spooler_queue.pop(0)
            self.root.after(0, self.update_chart)
            
        self.is_printing = False
        self.log("IDLE: Waiting for new jobs.")

    def update_chart(self):
        self.ax.clear()
        if not self.spooler_queue:
            self.ax.text(0.5, 0.5, "Spooler Empty", ha
