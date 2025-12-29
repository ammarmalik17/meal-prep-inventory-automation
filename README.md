# Meal Prep Inventory Automation System

This project automates meal counting and ingredient inventory calculations for a meal prep business, as outlined in the goals document.

## Overview

The system is designed to replace manual tracking methods, reduce errors, save time, and provide clear visibility into weekly stock requirements based on customer orders.

## Features

- Customer order tracking
- Automatic conversion of meal counts to ingredient requirements
- Weekly aggregation of ingredient needs
- Support for multiple meal types with different ingredient compositions
- Export to Excel spreadsheets with multiple sheets
- Easy adjustment of portion sizes and meal types

## Components

The system includes four main components as specified in the goals:

1. **Customer Orders Sheet** - Tracks customer meal orders
2. **Ingredient & Portion Definitions Sheet** - Defines ingredients required per meal type
3. **Ingredient Calculation Sheet** - Calculates total ingredient requirements based on orders
4. **Weekly Summary / Dashboard Sheet** - Provides aggregated view of weekly ingredient needs

## Getting Started

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the main application:
   ```
   python main.py
   ```

## Usage

The system can be used programmatically by creating an instance of `MealPrepInventorySystem`:

```python
from main import MealPrepInventorySystem

# Create system instance
system = MealPrepInventorySystem()

# Define ingredients for meal types
system.add_ingredient_definition("Grilled Chicken Bowl", "Chicken Breast", 0.2, "kg")
system.add_ingredient_definition("Grilled Chicken Bowl", "Brown Rice", 0.15, "kg")

# Add customer orders
system.add_customer_order("C001", "John Smith", "Grilled Chicken Bowl", 5, "Week 1")

# Calculate ingredient requirements
requirements = system.calculate_ingredient_requirements("Week 1")

# Generate weekly summary
summary = system.generate_weekly_summary("Week 1")

# Save to spreadsheet
system.save_to_spreadsheet("output.xlsx", "Week 1")
```

## GUI Usage

The system also includes a graphical user interface for non-technical staff:

```
python gui.py
```

The GUI provides:
- Tabbed interface for different functions
- Forms for adding customer orders and ingredient definitions
- Tables for viewing and managing data
- Menu options for saving/loading Excel files
- Calculation and summary generation tools

## Future Enhancements

Potential features that could be added in the future include:
- Cost tracking per ingredient
- Profit margin calculations
- Integration with supplier ordering quantities
- Charts for weekly trends
- CSV import for connecting to external order systems