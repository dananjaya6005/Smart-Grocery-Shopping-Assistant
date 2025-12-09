# rule_engine.py

"""
File 2: rule_engine.py
Purpose: Implements the core Rule-Based Reasoning logic (the "Inference Engine").
"""

import datetime
from knowledge_base import PURCHASE_HISTORY_ITEMS, SUBSTITUTION_RULES

def check_expiring_items(current_list):
    """
    Rule: If the item's expiry date is 3 days or less away from the current date,
    generate a string message (including handling already expired items).
    
    Args:
        current_list (dict): The current dictionary of items and their details.
        
    Returns:
        list: A list of warning/reminder strings.
    """
    warnings = []
    today = datetime.date.today()
    
    for item, details in current_list.items():
        expiry_str = details[1]
        try:
            expiry_date = datetime.datetime.strptime(expiry_str, "%Y-%m-%d").date()
            days_left = (expiry_date - today).days
            
            if days_left < 0:
                warnings.append(f"⚠️ EXPIRED: {item} expired on {expiry_str} ({abs(days_left)} days ago).")
            elif days_left <= 3:
                warnings.append(f"⚠️ EXPIRING SOON: {item} expires in {days_left} days ({expiry_str}).")
                
        except ValueError:
            warnings.append(f"❓ INVALID DATE: {item} has an invalid date format ({expiry_str}).")
            
    return warnings

def suggest_missing_items(current_list_keys):
    """
    Rule: If an item in PURCHASE_HISTORY_ITEMS is NOT present in the keys of the current_list,
    generate a suggestion string.
    
    Args:
        current_list_keys (iterable): The keys of the current grocery list.
        
    Returns:
        list: A list of suggestion strings.
    """
    suggestions = []
    # Normalize keys for case-insensitive comparison logic if needed, 
    # but for this simple version, we'll do direct string check as implied by prompt.
    # However, 'White Bread' in list vs 'Bread' in history might be tricky. 
    # The prompt implies simple checking.
    
    for history_item in PURCHASE_HISTORY_ITEMS:
        if history_item not in current_list_keys:
            suggestions.append(f"💡 MISSING: You usually buy {history_item}. Add to list?")
            
    return suggestions

def check_for_health_alternative(item_name):
    """
    Rule: If the item_name is a key in SUBSTITUTION_RULES, return the corresponding health tip string.
    
    Args:
        item_name (str): The name of the item being added.
        
    Returns:
        str or None: A tip string if a substitution exists, else None.
    """
    # specific check for precise key match
    if item_name in SUBSTITUTION_RULES:
        return f"🥗 HEALTH TIP: {SUBSTITUTION_RULES[item_name]}"
    
    # Optional: We could do case-insensitive check if we wanted to be more robust,
    # but strictly following the prompt's simplicity.
    return None
