import re
from typing import List, Dict, Any


def normalize_item(item: Any) -> str:
    """Convert any item to string and strip whitespace"""
    return str(item).strip()


def is_integer_string(s: str) -> bool:
    """Check if string matches ^-?\d+$ (optional minus, then digits only)"""
    return bool(re.match(r'^-?\d+$', s))


def is_alpha_string(s: str) -> bool:
    """Check if string matches ^[A-Za-z]+$ (letters only, one or more)"""
    return bool(re.match(r'^[A-Za-z]+$', s))


def classify_items(items: List[Any]) -> Dict[str, Any]:
    """
    Classify items into categories according to the exact specification:
    1. Convert to string and strip whitespace
    2. If matches ^-?\d+$ -> integer (classify by parity) 
    3. If matches ^[A-Za-z]+$ -> alphabetic (convert to uppercase)
    4. Else -> special_characters
    
    Returns dict with arrays and numeric sum
    """
    odd_numbers = []
    even_numbers = []
    alphabets = []
    special_characters = []
    numeric_sum = 0
    
    for item in items:
        # Step 1: Convert to string and normalize
        normalized = normalize_item(item)
        
        # Step 2: Check if it's an integer
        if is_integer_string(normalized):
            try:
                int_value = int(normalized)
                numeric_sum += int_value
                
                # Classify by parity and store original string
                if int_value % 2 == 0:
                    even_numbers.append(normalized)
                else:
                    odd_numbers.append(normalized)
            except ValueError:
                # Edge case: should not happen if regex works correctly
                special_characters.append(normalized)
        
        # Step 3: Check if it's purely alphabetic
        elif is_alpha_string(normalized):
            # Convert to uppercase for the alphabets array
            alphabets.append(normalized.upper())
            
        # Step 4: Everything else is special characters
        else:
            special_characters.append(normalized)
    
    return {
        'odd_numbers': odd_numbers,
        'even_numbers': even_numbers,
        'alphabets': alphabets,
        'special_characters': special_characters,
        'numeric_sum': numeric_sum
    }


def build_concat_string(original_items: List[Any], alpha_indices: List[int]) -> str:
    """
    Build concat_string according to exact specification:
    1. Extract all characters from alphabetic items (preserve original case)
    2. Concatenate in order
    3. Reverse the sequence
    4. Apply alternating caps (start with uppercase)
    """
    if not alpha_indices:
        return ""
    
    # Extract characters from original alphabetic items
    all_chars = []
    for idx in alpha_indices:
        if idx < len(original_items):
            item_str = str(original_items[idx]).strip()
            if is_alpha_string(item_str):
                all_chars.extend(list(item_str))
    
    if not all_chars:
        return ""
    
    # Reverse the character sequence
    reversed_chars = all_chars[::-1]
    
    # Apply alternating caps (start with uppercase)
    result_chars = []
    for i, char in enumerate(reversed_chars):
        if i % 2 == 0:  # Even index -> uppercase
            result_chars.append(char.upper())
        else:  # Odd index -> lowercase
            result_chars.append(char.lower())
    
    return ''.join(result_chars)


def process_bfhl_data(items: List[Any]) -> Dict[str, Any]:
    """
    Main processing function that combines classification and concat_string building
    """
    # Track original items and their indices for concat_string
    alpha_indices = []
    
    # First pass: identify alphabetic items by index
    for i, item in enumerate(items):
        normalized = normalize_item(item)
        if is_alpha_string(normalized):
            alpha_indices.append(i)
    
    # Classify all items
    classification = classify_items(items)
    
    # Build concat_string using original items
    concat_str = build_concat_string(items, alpha_indices)
    
    # Add concat_string to results
    classification['concat_string'] = concat_str
    
    return classification
