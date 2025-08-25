# Restaurant Billing Software

A comprehensive Python-based billing system for restaurants with GUI interface, database management, and reporting features.

## Features

- **Order Management**: Support for Dine-In and Takeaway orders
- **Menu Management**: Add, view, and manage menu items with categories and pricing
- **Billing System**: Automatic calculation of subtotal, GST, discounts, and total
- **Payment Methods**: Support for Cash, Card, and UPI payments
- **Database Storage**: SQLite database for storing menu, orders, and transaction history
- **Reports**: Daily sales reports, popular items analysis, and CSV export
- **Bill Export**: JSON format bill generation with complete transaction details

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Required packages: `tkinter`, `sqlite3`, `datetime`, `json`, `csv`

### Setup Steps

1. **Clone/Download the project**
   \`\`\`bash
   git clone <repository-url>
   cd restaurant_billing
   \`\`\`

2. **Install dependencies**
   \`\`\`bash
   # All required packages are part of Python standard library
   # No additional installation needed
   \`\`\`

3. **Run the application**
   \`\`\`bash
   python app.py
   \`\`\`

## Project Structure

\`\`\`
restaurant_billing/
├── app.py                 # Main application entry point
├── db/
│   └── restaurant.db      # SQLite database (auto-created)
├── data/
│   ├── menu.csv          # Sample menu data
│   ├── sample_bills.json # Sample bill examples
│   └── sales_report.csv  # Generated reports
├── ui/
│   └── main_ui.py        # Main GUI interface
├── utils/
│   ├── calculator.py     # Billing calculations
│   └── db_utils.py       # Database operations
└── README.md
\`\`\`

## Usage Guide

### 1. Billing Tab
- **Select Order Type**: Choose between Dine-In or Takeaway
- **Add Items**: Double-click menu items or use "Add to Order" button
- **Manage Order**: Remove items or clear entire order
- **Apply Discount**: Enter discount percentage (0-100%)
- **Select Payment**: Choose Cash, Card, or UPI
- **Generate Bill**: Creates bill and saves to database

### 2. Menu Management Tab
- **Add New Items**: Enter item name, category, price, and GST rate
- **View Menu**: See all current menu items with details
- **Categories**: Organize items by Appetizer, Main Course, Dessert, Beverage

### 3. Reports Tab
- **Daily Sales**: View today's sales summary
- **Popular Items**: See best-selling items with quantities and revenue
- **Export CSV**: Save reports to CSV format for external analysis

## Sample Test Cases

The application includes 5 test scenarios:

1. **Multiple Items with GST Only**
   - Margherita Pizza + 2 Coffees
   - Payment: Cash
   - Total: ₹479.85

2. **GST + Discount**
   - 2 Chicken Burgers + French Fries
   - 10% Discount + 5% GST
   - Payment: UPI
   - Total: ₹491.15

3. **Single Item Order**
   - Caesar Salad only
   - Payment: Card
   - Total: ₹156.45

4. **Large Order**
   - Multiple items across categories
   - Payment: Cash
   - Various quantities

5. **Edge Case: Empty Order**
   - System prevents bill generation
   - Shows appropriate warning message

## Database Schema

### Tables

1. **menu**
   - id (Primary Key)
   - item_name
   - category
   - price
   - gst_rate

2. **orders**
   - id (Primary Key)
   - order_type
   - subtotal
   - gst_amount
   - discount_amount
   - total_amount
   - payment_method
   - order_date

3. **order_items**
   - id (Primary Key)
   - order_id (Foreign Key)
   - item_name
   - quantity
   - unit_price
   - total_price

## Technical Details

- **GUI Framework**: Tkinter with ttk widgets for modern appearance
- **Database**: SQLite3 for lightweight, file-based storage
- **Calculations**: Automatic GST and discount calculations
- **Export Formats**: JSON for bills, CSV for reports
- **Error Handling**: Input validation and user-friendly error messages

## Future Enhancements

- PDF bill generation using reportlab
- Email/WhatsApp bill sharing
- Table management for dine-in orders
- Inventory tracking
- Multi-user login system
- Advanced reporting with charts

## Support

For issues or questions, please refer to the code comments or create an issue in the repository.
