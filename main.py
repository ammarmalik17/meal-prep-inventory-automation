"""
Meal Prep Inventory Automation System

This system automates meal counting and ingredient inventory calculations
for a meal prep business based on the defined project goals.
"""

import pandas as pd
from typing import Dict, List, Tuple
import json
from datetime import datetime


class MealPrepInventorySystem:
    """
    Core system for managing meal prep inventory automation.
    
    Features:
    - Customer order tracking
    - Ingredient conversion based on meal types
    - Weekly aggregation
    - Summary dashboard
    """
    
    def __init__(self):
        # Data structures for the different sheets/components
        self.customer_orders = pd.DataFrame(columns=['customer_id', 'customer_name', 'meal_type', 'quantity', 'week'])
        self.ingredient_definitions = pd.DataFrame(columns=['meal_type', 'ingredient', 'quantity_per_meal', 'unit'])
        self.ingredient_calculations = pd.DataFrame()
        self.weekly_summary = pd.DataFrame()
        
    def add_customer_order(self, customer_id: str, customer_name: str, meal_type: str, quantity: int, week: str):
        """Add a customer order to the system."""
        new_order = {
            'customer_id': customer_id,
            'customer_name': customer_name,
            'meal_type': meal_type,
            'quantity': quantity,
            'week': week
        }
        self.customer_orders = pd.concat([self.customer_orders, pd.DataFrame([new_order])], ignore_index=True)
        
    def add_ingredient_definition(self, meal_type: str, ingredient: str, quantity_per_meal: float, unit: str):
        """Define ingredients required for a meal type."""
        new_definition = {
            'meal_type': meal_type,
            'ingredient': ingredient,
            'quantity_per_meal': quantity_per_meal,
            'unit': unit
        }
        self.ingredient_definitions = pd.concat([self.ingredient_definitions, pd.DataFrame([new_definition])], ignore_index=True)
        
    def calculate_ingredient_requirements(self, week: str) -> pd.DataFrame:
        """Calculate total ingredient requirements for a given week."""
        # Filter orders for the specified week
        week_orders = self.customer_orders[self.customer_orders['week'] == week]
        
        # Create a detailed breakdown of ingredients needed
        ingredient_requirements = []
        
        for _, order in week_orders.iterrows():
            meal_type = order['meal_type']
            quantity = order['quantity']
            
            # Find ingredients for this meal type
            meal_ingredients = self.ingredient_definitions[self.ingredient_definitions['meal_type'] == meal_type]
            
            for _, ingredient_row in meal_ingredients.iterrows():
                total_quantity = quantity * ingredient_row['quantity_per_meal']
                
                ingredient_requirements.append({
                    'customer_id': order['customer_id'],
                    'customer_name': order['customer_name'],
                    'meal_type': meal_type,
                    'quantity_ordered': quantity,
                    'ingredient': ingredient_row['ingredient'],
                    'quantity_needed': total_quantity,
                    'unit': ingredient_row['unit'],
                    'week': week
                })
        
        # Aggregate by ingredient for total requirements
        df = pd.DataFrame(ingredient_requirements)
        if not df.empty:
            # Group by ingredient to get total quantities needed
            aggregated = df.groupby(['ingredient', 'unit', 'week']).agg({
                'quantity_needed': 'sum',
                'customer_name': lambda x: ', '.join(x.unique())
            }).reset_index()
            
            # Rename the customer_name column to indicate it contains multiple customers
            aggregated.rename(columns={'customer_name': 'customers'}, inplace=True)
            
            self.ingredient_calculations = aggregated
            return aggregated
        else:
            return pd.DataFrame()
    
    def generate_weekly_summary(self, week: str) -> pd.DataFrame:
        """Generate a summary of ingredient requirements for the week."""
        if self.ingredient_calculations.empty or self.ingredient_calculations['week'].iloc[0] != week:
            self.calculate_ingredient_requirements(week)
        
        # Return the weekly summary
        self.weekly_summary = self.ingredient_calculations[self.ingredient_calculations['week'] == week]
        return self.weekly_summary
    
    def save_to_spreadsheet(self, filename: str, week: str):
        """Save all sheets to an Excel file."""
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Customer Orders Sheet
            self.customer_orders.to_excel(writer, sheet_name='Customer Orders', index=False)
            
            # Ingredient Definitions Sheet
            self.ingredient_definitions.to_excel(writer, sheet_name='Ingredient Definitions', index=False)
            
            # Calculate and save ingredient calculations
            self.calculate_ingredient_requirements(week)
            self.ingredient_calculations.to_excel(writer, sheet_name='Ingredient Calculations', index=False)
            
            # Generate and save weekly summary
            self.generate_weekly_summary(week)
            self.weekly_summary.to_excel(writer, sheet_name='Weekly Summary', index=False)
    
    def load_from_spreadsheet(self, filename: str):
        """Load data from an Excel file."""
        try:
            self.customer_orders = pd.read_excel(filename, sheet_name='Customer Orders')
            self.ingredient_definitions = pd.read_excel(filename, sheet_name='Ingredient Definitions')
        except Exception as e:
            print(f"Error loading spreadsheet: {e}")
            # Initialize with empty DataFrames if file doesn't exist or has issues
            self.customer_orders = pd.DataFrame(columns=['customer_id', 'customer_name', 'meal_type', 'quantity', 'week'])
            self.ingredient_definitions = pd.DataFrame(columns=['meal_type', 'ingredient', 'quantity_per_meal', 'unit'])


def main():
    """Example usage of the Meal Prep Inventory System."""
    print("Meal Prep Inventory Automation System")
    print("=" * 40)
    
    # Initialize the system
    system = MealPrepInventorySystem()
    
    # Add some sample ingredient definitions
    system.add_ingredient_definition("Grilled Chicken Bowl", "Chicken Breast", 0.2, "kg")
    system.add_ingredient_definition("Grilled Chicken Bowl", "Brown Rice", 0.15, "kg")
    system.add_ingredient_definition("Grilled Chicken Bowl", "Mixed Vegetables", 0.1, "kg")
    system.add_ingredient_definition("Beef Stir Fry", "Beef", 0.18, "kg")
    system.add_ingredient_definition("Beef Stir Fry", "White Rice", 0.15, "kg")
    system.add_ingredient_definition("Beef Stir Fry", "Mixed Stir Fry Vegetables", 0.12, "kg")
    system.add_ingredient_definition("Salmon Salad", "Salmon Fillet", 0.15, "kg")
    system.add_ingredient_definition("Salmon Salad", "Mixed Greens", 0.08, "kg")
    system.add_ingredient_definition("Salmon Salad", "Cherry Tomatoes", 0.05, "kg")
    
    # Add some sample customer orders
    system.add_customer_order("C001", "John Smith", "Grilled Chicken Bowl", 5, "Week 1")
    system.add_customer_order("C002", "Jane Doe", "Beef Stir Fry", 4, "Week 1")
    system.add_customer_order("C003", "Bob Johnson", "Salmon Salad", 3, "Week 1")
    system.add_customer_order("C001", "John Smith", "Beef Stir Fry", 2, "Week 1")  # Additional order
    
    # Calculate ingredient requirements for the week
    requirements = system.calculate_ingredient_requirements("Week 1")
    
    print("\nIngredient Requirements for Week 1:")
    print(requirements.to_string(index=False))
    
    # Generate weekly summary
    summary = system.generate_weekly_summary("Week 1")
    
    print("\nWeekly Summary:")
    print(summary.to_string(index=False))
    
    # Save to spreadsheet
    filename = f"meal_prep_inventory_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    system.save_to_spreadsheet(filename, "Week 1")
    print(f"\nData saved to {filename}")
    
    print("\nSystem initialized and sample data processed successfully!")


if __name__ == "__main__":
    main()