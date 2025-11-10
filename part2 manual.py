
def sort_dicts_by_key_manual(items, key):
    
    def get_value(item):
        value = item.get(key, 0)
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0  

    return sorted(items, key=get_value)

sample = [
    {"name": "apple", "price": "2.50"},
    {"name": "banana", "price": 1},
    {"name": "pear", "price": None},
    {"name": "orange"},
    {"name": "kiwi", "price": "10"},
    {"name": "grape", "price": "2.5"},
    {"name": "mango", "price": "2"},
    {"name": "berry", "price": "abc"},
]

print("Original:")
for item in sample:
    print(item)

print("\nSorted by price (manual implementation):")
for item in sort_dicts_by_key_manual(sample, "price"):
    print(item)
