# knowledge_base.py

"""
File 1: knowledge_base.py
Purpose: Stores all static, hard-coded data representing the system's "Knowledge Base" (Facts and Rules).
"""

# The starting set of facts.
# Keys are item names (strings).
# Values are lists: [quantity_string, expiry_date_string (YYYY-MM-DD)].
INITIAL_GROCERY_LIST = {
    "Milk": ["2 Liters", "2025-12-10"],
    "Eggs": ["1 Dozen", "2025-12-15"],
    "White Bread": ["1 Loaf", "2025-12-09"],
    "Rice": ["5 Kg", "2026-01-01"]
}

# Rule set for predicting missing items (frequently bought items).
PURCHASE_HISTORY_ITEMS = [
    "Milk",
    "Eggs",
    "Bread",
    "Butter",
    "Apples",
    "Bananas",
    "Chicken",
    "Rice"
]

# Rule set for healthier alternatives.
# Keys are less healthy items, values are suggestions.
SUBSTITUTION_RULES = {
    "White Bread": "Try Whole Wheat or Multigrain Bread for more fiber.",
    "Soda": "Consider Sparkling Water with lime instead of sugary soda.",
    "Chips": "How about Air-Popped Popcorn or Veggie Sticks?",
    "Candy": "Fresh Fruit or Dark Chocolate is a healthier sweet treat.",
    "Ice Cream": "Frozen Yogurt or Sorbet has less fat.",
    "Sugary Cereal": "Oatmeal with fresh fruit is a heart-healthy start."
}
