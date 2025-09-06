# This file will contain the GUI code.
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from nr_utils import calculate_tbs

# Placeholder for the main application class
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NR TBS Calculator")
        self.geometry("400x400") # Increased height to fit all elements
        self.create_widgets()

    def create_widgets(self):
        # Frame for inputs
        input_frame = ttk.LabelFrame(self, text="Inputs")
        input_frame.pack(padx=10, pady=10, fill="x", expand=True)

        # Number of PRBs
        ttk.Label(input_frame, text="Number of PRBs:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.n_prb_var = tk.StringVar(value="106")
        ttk.Entry(input_frame, textvariable=self.n_prb_var).grid(row=0, column=1, padx=5, pady=5)

        # MCS Index
        ttk.Label(input_frame, text="MCS Index:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.mcs_index_var = tk.StringVar(value="14")
        ttk.Entry(input_frame, textvariable=self.mcs_index_var).grid(row=1, column=1, padx=5, pady=5)

        # MCS Table
        ttk.Label(input_frame, text="MCS Table:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.mcs_table_var = tk.IntVar(value=1)
        ttk.Combobox(input_frame, textvariable=self.mcs_table_var, values=[1, 2, 3]).grid(row=2, column=1, padx=5, pady=5)

        # Number of Layers
        ttk.Label(input_frame, text="Number of Layers:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.num_layers_var = tk.StringVar(value="2")
        ttk.Entry(input_frame, textvariable=self.num_layers_var).grid(row=3, column=1, padx=5, pady=5)

        # Number of Symbols
        ttk.Label(input_frame, text="Number of Symbols:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.num_symbols_var = tk.StringVar(value="14")
        ttk.Entry(input_frame, textvariable=self.num_symbols_var).grid(row=4, column=1, padx=5, pady=5)

        # Overhead
        ttk.Label(input_frame, text="Overhead per PRB:").grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.overhead_var = tk.StringVar(value="0")
        ttk.Entry(input_frame, textvariable=self.overhead_var).grid(row=5, column=1, padx=5, pady=5)

        # Calculate Button
        ttk.Button(self, text="Calculate", command=self.on_calculate).pack(padx=10, pady=10)

        # Frame for outputs
        output_frame = ttk.LabelFrame(self, text="Outputs")
        output_frame.pack(padx=10, pady=10, fill="x", expand=True)

        # TBS
        ttk.Label(output_frame, text="TBS:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.tbs_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.tbs_var).grid(row=0, column=1, padx=5, pady=5, sticky="w")

        # Modulation Order
        ttk.Label(output_frame, text="Modulation Order (Qm):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.qm_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.qm_var).grid(row=1, column=1, padx=5, pady=5, sticky="w")

        # Coding Rate
        ttk.Label(output_frame, text="Coding Rate (R):").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.r_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.r_var).grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # Base Graph
        ttk.Label(output_frame, text="Base Graph:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.bg_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.bg_var).grid(row=3, column=1, padx=5, pady=5, sticky="w")

        # Num CBs
        ttk.Label(output_frame, text="Number of CBs:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.num_cb_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.num_cb_var).grid(row=4, column=1, padx=5, pady=5, sticky="w")

        # CB Sizes
        ttk.Label(output_frame, text="CB Sizes:").grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.cb_sizes_var = tk.StringVar()
        ttk.Label(output_frame, textvariable=self.cb_sizes_var, wraplength=250).grid(row=5, column=1, padx=5, pady=5, sticky="w")

    def on_calculate(self):
        try:
            n_prb = int(self.n_prb_var.get())
            mcs_index = int(self.mcs_index_var.get())
            mcs_table_num = self.mcs_table_var.get()
            num_layers = int(self.num_layers_var.get())
            num_symbols = int(self.num_symbols_var.get())
            overhead = int(self.overhead_var.get())

            results = calculate_tbs(
                n_prb, mcs_index, mcs_table_num, num_layers, num_symbols, overhead
            )

            if "error" in results:
                messagebox.showerror("Error", results["error"])
                return

            self.tbs_var.set(str(results["tbs"]))
            self.qm_var.set(str(results["Qm"]))
            self.r_var.set(f"{results['R']:.4f}")
            self.bg_var.set(results["base_graph"])
            self.num_cb_var.set(str(results["num_cb"]))

            cb_sizes_str = ""
            for size, count in results["cb_sizes"].items():
                cb_sizes_str += f"{count} x {size} bits, "
            self.cb_sizes_var.set(cb_sizes_str.strip(", "))

        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter integers for all fields.")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
