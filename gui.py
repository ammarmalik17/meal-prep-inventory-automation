"""
GUI for Meal Prep Inventory Automation System

This module provides a graphical user interface for the meal prep inventory system,
making it accessible to non-technical staff with an intuitive interface.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
from main import MealPrepInventorySystem
from datetime import datetime


class MealPrepInventoryGUI:
    """
    Graphical User Interface for the Meal Prep Inventory System.
    Provides an intuitive interface for non-technical staff to manage
    customer orders, ingredient definitions, and generate reports.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Meal Prep Inventory Automation System")
        self.root.geometry("900x700")
        
        # Initialize the inventory system
        self.system = MealPrepInventorySystem()
        
        # Create the main notebook (tabbed interface)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_customer_orders_tab()
        self.create_ingredient_definitions_tab()
        self.create_calculations_tab()
        self.create_weekly_summary_tab()
        
        # Create menu bar
        self.create_menu_bar()
        
    def create_menu_bar(self):
        """Create the menu bar with file operations."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Save to Excel", command=self.save_to_excel)
        file_menu.add_command(label="Load from Excel", command=self.load_from_excel)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Calculate Requirements", command=self.calculate_requirements)
        
    def create_customer_orders_tab(self):
        """Create the Customer Orders tab."""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Customer Orders")
        
        # Form for adding new orders
        form_frame = ttk.LabelFrame(frame, text="Add New Order", padding=10)
        form_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Customer ID
        ttk.Label(form_frame, text="Customer ID:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.customer_id_var = tk.StringVar()
        customer_id_entry = ttk.Entry(form_frame, textvariable=self.customer_id_var, width=20)
        customer_id_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        
        # Customer Name
        ttk.Label(form_frame, text="Customer Name:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=2)
        self.customer_name_var = tk.StringVar()
        customer_name_entry = ttk.Entry(form_frame, textvariable=self.customer_name_var, width=20)
        customer_name_entry.grid(row=0, column=3, sticky=tk.W, padx=5, pady=2)
        
        # Meal Type
        ttk.Label(form_frame, text="Meal Type:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.meal_type_var = tk.StringVar()
        meal_type_combo = ttk.Combobox(form_frame, textvariable=self.meal_type_var, width=18, state="readonly")
        meal_type_combo.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        # We'll update the values dynamically based on ingredient definitions
        
        # Quantity
        ttk.Label(form_frame, text="Quantity:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=2)
        self.quantity_var = tk.StringVar()
        quantity_entry = ttk.Entry(form_frame, textvariable=self.quantity_var, width=20)
        quantity_entry.grid(row=1, column=3, sticky=tk.W, padx=5, pady=2)
        
        # Week
        ttk.Label(form_frame, text="Week:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        self.week_var = tk.StringVar(value=datetime.now().strftime("Week %U"))
        week_entry = ttk.Entry(form_frame, textvariable=self.week_var, width=20)
        week_entry.grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)
        
        # Add button
        add_button = ttk.Button(form_frame, text="Add Order", command=self.add_customer_order)
        add_button.grid(row=2, column=2, columnspan=2, pady=10)
        
        # Orders table
        table_frame = ttk.LabelFrame(frame, text="Customer Orders", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create treeview for orders
        columns = ("Customer ID", "Customer Name", "Meal Type", "Quantity", "Week")
        self.orders_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        for col in columns:
            self.orders_tree.heading(col, text=col)
            self.orders_tree.column(col, width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.orders_tree.yview)
        self.orders_tree.configure(yscrollcommand=scrollbar.set)
        
        self.orders_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Refresh the meal types in the combobox
        self.refresh_meal_types()
        
    def create_ingredient_definitions_tab(self):
        """Create the Ingredient Definitions tab."""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Ingredient Definitions")
        
        # Form for adding new ingredient definitions
        form_frame = ttk.LabelFrame(frame, text="Add New Ingredient Definition", padding=10)
        form_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Meal Type
        ttk.Label(form_frame, text="Meal Type:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.def_meal_type_var = tk.StringVar()
        def_meal_type_entry = ttk.Entry(form_frame, textvariable=self.def_meal_type_var, width=20)
        def_meal_type_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        
        # Ingredient
        ttk.Label(form_frame, text="Ingredient:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=2)
        self.ingredient_var = tk.StringVar()
        ingredient_entry = ttk.Entry(form_frame, textvariable=self.ingredient_var, width=20)
        ingredient_entry.grid(row=0, column=3, sticky=tk.W, padx=5, pady=2)
        
        # Quantity per Meal
        ttk.Label(form_frame, text="Quantity per Meal:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.quantity_per_meal_var = tk.StringVar()
        quantity_per_meal_entry = ttk.Entry(form_frame, textvariable=self.quantity_per_meal_var, width=20)
        quantity_per_meal_entry.grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        
        # Unit
        ttk.Label(form_frame, text="Unit:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=2)
        self.unit_var = tk.StringVar()
        unit_combo = ttk.Combobox(form_frame, textvariable=self.unit_var, values=["kg", "g", "lb", "oz", "pieces", "cups"], state="readonly", width=18)
        unit_combo.grid(row=1, column=3, sticky=tk.W, padx=5, pady=2)
        
        # Add button
        add_def_button = ttk.Button(form_frame, text="Add Definition", command=self.add_ingredient_definition)
        add_def_button.grid(row=2, column=0, columnspan=4, pady=10)
        
        # Definitions table
        table_frame = ttk.LabelFrame(frame, text="Ingredient Definitions", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create treeview for definitions
        columns = ("Meal Type", "Ingredient", "Quantity per Meal", "Unit")
        self.definitions_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        for col in columns:
            self.definitions_tree.heading(col, text=col)
            self.definitions_tree.column(col, width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.definitions_tree.yview)
        self.definitions_tree.configure(yscrollcommand=scrollbar.set)
        
        self.definitions_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def create_calculations_tab(self):
        """Create the Ingredient Calculations tab."""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Ingredient Calculations")
        
        # Controls
        controls_frame = ttk.Frame(frame)
        controls_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(controls_frame, text="Week:").pack(side=tk.LEFT, padx=5)
        self.calc_week_var = tk.StringVar(value=datetime.now().strftime("Week %U"))
        calc_week_entry = ttk.Entry(controls_frame, textvariable=self.calc_week_var, width=20)
        calc_week_entry.pack(side=tk.LEFT, padx=5)
        
        calc_button = ttk.Button(controls_frame, text="Calculate Requirements", command=self.calculate_requirements)
        calc_button.pack(side=tk.LEFT, padx=5)
        
        # Results table
        table_frame = ttk.LabelFrame(frame, text="Calculated Ingredient Requirements", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create treeview for calculations
        columns = ("Ingredient", "Quantity Needed", "Unit", "Customers")
        self.calculations_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        for col in columns:
            self.calculations_tree.heading(col, text=col)
            self.calculations_tree.column(col, width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.calculations_tree.yview)
        self.calculations_tree.configure(yscrollcommand=scrollbar.set)
        
        self.calculations_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def create_weekly_summary_tab(self):
        """Create the Weekly Summary tab."""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Weekly Summary")
        
        # Controls
        controls_frame = ttk.Frame(frame)
        controls_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(controls_frame, text="Week:").pack(side=tk.LEFT, padx=5)
        self.summary_week_var = tk.StringVar(value=datetime.now().strftime("Week %U"))
        summary_week_entry = ttk.Entry(controls_frame, textvariable=self.summary_week_var, width=20)
        summary_week_entry.pack(side=tk.LEFT, padx=5)
        
        summary_button = ttk.Button(controls_frame, text="Generate Summary", command=self.generate_summary)
        summary_button.pack(side=tk.LEFT, padx=5)
        
        # Summary table
        table_frame = ttk.LabelFrame(frame, text="Weekly Summary", padding=10)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create treeview for summary
        columns = ("Ingredient", "Quantity Needed", "Unit", "Customers")
        self.summary_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        for col in columns:
            self.summary_tree.heading(col, text=col)
            self.summary_tree.column(col, width=150)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.summary_tree.yview)
        self.summary_tree.configure(yscrollcommand=scrollbar.set)
        
        self.summary_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def add_customer_order(self):
        """Add a customer order from the form."""
        try:
            customer_id = self.customer_id_var.get().strip()
            customer_name = self.customer_name_var.get().strip()
            meal_type = self.meal_type_var.get().strip()
            quantity_str = self.quantity_var.get().strip()
            week = self.week_var.get().strip()
            
            if not all([customer_id, customer_name, meal_type, quantity_str, week]):
                messagebox.showerror("Error", "Please fill in all fields.")
                return
            
            quantity = int(quantity_str)
            
            if quantity <= 0:
                messagebox.showerror("Error", "Quantity must be a positive number.")
                return
                
            self.system.add_customer_order(customer_id, customer_name, meal_type, quantity, week)
            self.refresh_orders_display()
            
            # Clear the form
            self.customer_id_var.set("")
            self.customer_name_var.set("")
            self.meal_type_var.set("")
            self.quantity_var.set("")
            
            messagebox.showinfo("Success", f"Order for {customer_name} added successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid quantity (number).")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def add_ingredient_definition(self):
        """Add an ingredient definition from the form."""
        try:
            meal_type = self.def_meal_type_var.get().strip()
            ingredient = self.ingredient_var.get().strip()
            quantity_str = self.quantity_per_meal_var.get().strip()
            unit = self.unit_var.get().strip()
            
            if not all([meal_type, ingredient, quantity_str, unit]):
                messagebox.showerror("Error", "Please fill in all fields.")
                return
            
            quantity_per_meal = float(quantity_str)
            
            if quantity_per_meal <= 0:
                messagebox.showerror("Error", "Quantity per meal must be a positive number.")
                return
                
            self.system.add_ingredient_definition(meal_type, ingredient, quantity_per_meal, unit)
            self.refresh_definitions_display()
            self.refresh_meal_types()  # Update meal types in the customer orders tab
            
            # Clear the form
            self.def_meal_type_var.set("")
            self.ingredient_var.set("")
            self.quantity_per_meal_var.set("")
            self.unit_var.set("")
            
            messagebox.showinfo("Success", f"Ingredient definition for {meal_type} added successfully!")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid quantity per meal (number).")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def calculate_requirements(self):
        """Calculate ingredient requirements for the specified week."""
        try:
            week = self.calc_week_var.get().strip()
            
            if not week:
                messagebox.showerror("Error", "Please enter a week.")
                return
            
            requirements = self.system.calculate_ingredient_requirements(week)
            
            # Clear the current treeview
            for item in self.calculations_tree.get_children():
                self.calculations_tree.delete(item)
            
            # Insert new data
            if not requirements.empty:
                for _, row in requirements.iterrows():
                    self.calculations_tree.insert("", "end", values=(
                        row['ingredient'],
                        f"{row['quantity_needed']:.2f}",
                        row['unit'],
                        row['customers']
                    ))
            else:
                messagebox.showinfo("Info", f"No orders found for {week}.")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during calculation: {str(e)}")
    
    def generate_summary(self):
        """Generate weekly summary for the specified week."""
        try:
            week = self.summary_week_var.get().strip()
            
            if not week:
                messagebox.showerror("Error", "Please enter a week.")
                return
            
            summary = self.system.generate_weekly_summary(week)
            
            # Clear the current treeview
            for item in self.summary_tree.get_children():
                self.summary_tree.delete(item)
            
            # Insert new data
            if not summary.empty:
                for _, row in summary.iterrows():
                    self.summary_tree.insert("", "end", values=(
                        row['ingredient'],
                        f"{row['quantity_needed']:.2f}",
                        row['unit'],
                        row['customers']
                    ))
            else:
                messagebox.showinfo("Info", f"No data found for {week}.")
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during summary generation: {str(e)}")
    
    def refresh_orders_display(self):
        """Refresh the customer orders display."""
        # Clear the current treeview
        for item in self.orders_tree.get_children():
            self.orders_tree.delete(item)
        
        # Insert new data
        for _, row in self.system.customer_orders.iterrows():
            self.orders_tree.insert("", "end", values=(
                row['customer_id'],
                row['customer_name'],
                row['meal_type'],
                row['quantity'],
                row['week']
            ))
    
    def refresh_definitions_display(self):
        """Refresh the ingredient definitions display."""
        # Clear the current treeview
        for item in self.definitions_tree.get_children():
            self.definitions_tree.delete(item)
        
        # Insert new data
        for _, row in self.system.ingredient_definitions.iterrows():
            self.definitions_tree.insert("", "end", values=(
                row['meal_type'],
                row['ingredient'],
                row['quantity_per_meal'],
                row['unit']
            ))
    
    def refresh_meal_types(self):
        """Refresh the meal types in the combobox."""
        # Get unique meal types from ingredient definitions
        meal_types = self.system.ingredient_definitions['meal_type'].unique().tolist()
        # Update the combobox values
        self.meal_type_var.set("")
        # Update the combobox in the customer orders tab
        # We need to access the combobox directly
        for child in self.notebook.winfo_children():
            if "customer orders" in str(child).lower():
                # Find the combobox in the customer orders tab
                for widget in child.winfo_children():
                    if isinstance(widget, tk.LabelFrame):
                        for subwidget in widget.winfo_children():
                            if isinstance(subwidget, tk.Frame):
                                for entry_widget in subwidget.winfo_children():
                                    if str(entry_widget).endswith('!combobox'):
                                        entry_widget['values'] = meal_types
                break
    
    def save_to_excel(self):
        """Save data to Excel file."""
        try:
            week = self.calc_week_var.get().strip() or self.summary_week_var.get().strip() or datetime.now().strftime("Week %U")
            
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                title="Save to Excel"
            )
            
            if filename:
                self.system.save_to_spreadsheet(filename, week)
                messagebox.showinfo("Success", f"Data saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while saving: {str(e)}")
    
    def load_from_excel(self):
        """Load data from Excel file."""
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                title="Load from Excel"
            )
            
            if filename:
                self.system.load_from_spreadsheet(filename)
                self.refresh_orders_display()
                self.refresh_definitions_display()
                messagebox.showinfo("Success", f"Data loaded from {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while loading: {str(e)}")


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = MealPrepInventoryGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()