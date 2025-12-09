# grocery_assistant_gui.py



import tkinter as tk
from tkinter import messagebox
import knowledge_base
import rule_engine

class GroceryAssistantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Grocery Shopping Assistant")
        self.root.geometry("900x600")

        # Initialize Data (Fact Assertion)
        # We copy the initial dictionary so we don't modify the knowledge base directly
        self.current_list = knowledge_base.INITIAL_GROCERY_LIST.copy()

        # --- GUI Layout ---
        
        # 1. Input Frame (Top)
        self.input_frame = tk.LabelFrame(root, text="Add New Item", padx=10, pady=10)
        self.input_frame.pack(fill="x", padx=10, pady=5)

        # Item Name
        tk.Label(self.input_frame, text="Item Name:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_name = tk.Entry(self.input_frame, width=20)
        self.entry_name.grid(row=0, column=1, padx=5, pady=5)

        # Quantity
        tk.Label(self.input_frame, text="Quantity:").grid(row=0, column=2, padx=5, pady=5)
        self.entry_quantity = tk.Entry(self.input_frame, width=15)
        self.entry_quantity.grid(row=0, column=3, padx=5, pady=5)

        # Expiry Date
        tk.Label(self.input_frame, text="Expiry Date (YYYY-MM-DD):").grid(row=0, column=4, padx=5, pady=5)
        self.entry_expiry = tk.Entry(self.input_frame, width=15)
        self.entry_expiry.grid(row=0, column=5, padx=5, pady=5)

        # Buttons
        self.btn_add = tk.Button(self.input_frame, text="Add Item", command=self.add_item, bg="#e1f5fe")
        self.btn_add.grid(row=0, column=6, padx=10, pady=5)
        
        # 2. Control/Status Frame
        self.control_frame = tk.Frame(root, pady=5)
        self.control_frame.pack(fill="x", padx=10)
        
        self.btn_check = tk.Button(self.control_frame, text="Run Full Check", command=self.run_full_check, bg="#c8e6c9", font=("Arial", 10, "bold"))
        self.btn_check.pack()

        # 3. Display Area (Split Left and Right)
        self.display_frame = tk.Frame(root)
        self.display_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Left: Current List
        self.left_frame = tk.LabelFrame(self.display_frame, text="Current Grocery List", padx=5, pady=5)
        self.left_frame.pack(side="left", fill="both", expand=True)
        
        self.list_display = tk.Text(self.left_frame, height=20, width=40, state=tk.DISABLED)
        self.list_display.pack(fill="both", expand=True)

        # Right: Suggestions/Warnings
        self.right_frame = tk.LabelFrame(self.display_frame, text="Smart Suggestions & Warnings", padx=5, pady=5)
        self.right_frame.pack(side="right", fill="both", expand=True)

        self.suggestions_display = tk.Text(self.right_frame, height=20, width=40, state=tk.DISABLED, fg="#d32f2f")
        self.suggestions_display.pack(fill="both", expand=True)

        # Initial Run
        self.run_full_check()

    def add_item(self):
        """
        Gets input from entry fields, updates facts, triggers health check, clears entries, and refreshes displays.
        """
        name = self.entry_name.get().strip()
        quantity = self.entry_quantity.get().strip()
        expiry = self.entry_expiry.get().strip()

        if not name or not quantity or not expiry:
            messagebox.showerror("Input Error", "Please fill in all fields (Name, Quantity, Date).")
            return

        # Basic Date Validation to ensure robustness
        # Although rule_engine handles parsing errors, it's good to validate before adding if possible,
        # or we just rely on the rule engine's check later. The prompt asks to handle errors.
        # We will allow adding it even if "bad" so the system can flag it as "Invalid Date" later (as per rule_engine logic),
        # Or we can enforce it here. The prompt says "ensure the code is robust... perhaps by wrapping date conversions... as implemented in rule_engine.py".
        # So correct behavior is likely to accept the string and let the engine validate/complain.
        
        # Update Knowledge Base (Fact Assertion)
        # Title case for consistency
        name_clean = name.title() 
        self.current_list[name_clean] = [quantity, expiry]

        # Trigger Immediate Health Check
        health_tip = rule_engine.check_for_health_alternative(name_clean)
        if health_tip:
            messagebox.showinfo("Health Tip", health_tip)

        # Clear fields
        self.entry_name.delete(0, tk.END)
        self.entry_quantity.delete(0, tk.END)
        self.entry_expiry.delete(0, tk.END)

        # Refresh
        self.run_full_check()

    def run_full_check(self):
        """
        Clears and repopulates displays. Calls rule engine functions.
        """
        # 1. Update List Display
        self.list_display.config(state=tk.NORMAL)
        self.list_display.delete("1.0", tk.END)
        
        if not self.current_list:
            self.list_display.insert(tk.END, "(List is empty)")
        else:
            for item, details in self.current_list.items():
                # details is [quantity, expiry]
                self.list_display.insert(tk.END, f"• {item}\n  Qty: {details[0]}, Exp: {details[1]}\n\n")
        
        self.list_display.config(state=tk.DISABLED)

        # 2. Run Rules
        # Rule 1: Expiring Items
        expiry_warnings = rule_engine.check_expiring_items(self.current_list)
        
        # Rule 2: Missing Items
        missing_suggestions = rule_engine.suggest_missing_items(self.current_list.keys())

        # Collect Health Tips for *current* items (to show in the panel as persistent advice)
        health_tips = []
        for item in self.current_list.keys():
            tip = rule_engine.check_for_health_alternative(item)
            if tip:
                health_tips.append(f"For {item}: {tip}")

        # 3. Update Suggestions Display
        self.suggestions_display.config(state=tk.NORMAL)
        self.suggestions_display.delete("1.0", tk.END)

        # Display Sections
        if expiry_warnings:
            self.suggestions_display.insert(tk.END, "--- ⚠️ EXPIRY ALERTS ---\n")
            for warn in expiry_warnings:
                self.suggestions_display.insert(tk.END, f"{warn}\n")
            self.suggestions_display.insert(tk.END, "\n")
        
        if missing_suggestions:
            self.suggestions_display.insert(tk.END, "--- 💡 MISSING ITEMS ---\n")
            for sugg in missing_suggestions:
                self.suggestions_display.insert(tk.END, f"{sugg}\n")
            self.suggestions_display.insert(tk.END, "\n")

        if health_tips:
            self.suggestions_display.insert(tk.END, "--- 🥗 HEALTHIER CHOICES ---\n")
            for tip in health_tips:
                self.suggestions_display.insert(tk.END, f"{tip}\n")
            self.suggestions_display.insert(tk.END, "\n")

        if not (expiry_warnings or missing_suggestions or health_tips):
            self.suggestions_display.insert(tk.END, "✅ Everything looks good!")

        self.suggestions_display.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = GroceryAssistantApp(root)
    root.mainloop()
