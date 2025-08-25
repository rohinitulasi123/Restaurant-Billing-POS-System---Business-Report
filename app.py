"""
Restaurant Billing Software - Main Application Entry Point
"""
import tkinter as tk
from ui.main_ui import RestaurantBillingApp

def main():
    root = tk.Tk()
    app = RestaurantBillingApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
