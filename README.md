# Smart Grocery Shopping Assistant

A Python Tkinter mini-project that helps manage grocery shopping with rule-based logic for expiry warnings, missing item suggestions, and health tips.

## Files
1.  **knowledge_base.py**: Stores the static data (facts and rules).
2.  **rule_engine.py**: Contains the logic to process rules.
3.  **grocery_assistant_gui.py**: The main application with the graphical user interface.

## How to Run

1.  Ensure you have Python installed.
2.  Open a terminal/command prompt.
3.  Navigate to this folder:
    ```bash
    cd "c:\Users\Dana\Desktop\New folder"
    ```
4.  Run the application:
    ```bash
    python grocery_assistant_gui.py
    ```

## Features
-   **Add Items**: Input item name, quantity, and expiry date.
-   **Expiry Alerts**: Warns if items are expiring within 3 days or have expired.
-   **Missing Items**: Suggests items from your purchase history that are missing from the current list.
-   **Health Tips**: Provides healthy substitution suggestions for specific items (e.g., Soda, Chips).
