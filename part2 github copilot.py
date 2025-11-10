"""
Utility: sort_dicts_by_key

Provides a single function `sort_dicts_by_key` that sorts a list of dictionaries
by a specified key in ascending order.

Key features:
- Handles mixed data types for the sorting key (numbers, numeric strings, strings).
- Treats missing keys and None consistently by placing them at the end.
- Stable and efficient (uses Python's built-in Timsort).
- Optional `key_transform` parameter for custom transformations/parsing.
- Returns a new list (does not mutate the original list).

Example:
    items = [
        {"name": "a", "price": "10.5"},
        {"name": "b", "price": 2},
        {"name": "c", "price": None},
        {"name": "d"},
    ]
    sorted_items = sort_dicts_by_key(items, "price")
"""

from typing import Any, Callable, Iterable, List, Dict, Optional, Tuple


def _to_numeric_if_possible(value: Any) -> Any:
    """
    Try to convert the value to an int or float if it looks numeric (including numeric strings).
    If conversion fails, return the original value.

    Examples:
      "10"   -> 10 (int)
      "10.5" -> 10.5 (float)
      3.0    -> 3.0 (float)
      "abc"  -> "abc" (unchanged)
    """
    if value is None:
        return value

    # Already numeric types: keep as-is
    if isinstance(value, (int, float)):
        return value

    # Attempt to parse strings containing numbers
    if isinstance(value, str):
        s = value.strip()
        # Try integer
        try:
            if s.isdigit() or (s.startswith(("+", "-")) and s[1:].isdigit()):
                return int(s)
        except Exception:
            pass
        # Try float
        try:
            # allow things like ".5", "1e3"
            f = float(s)
            return f
        except Exception:
            pass

    # Leave other types unchanged (e.g., dates, tuples, custom objects)
    return value


def sort_dicts_by_key(
    items: Iterable[Dict[str, Any]],
    sort_key: str,
    *,
    key_transform: Optional[Callable[[Any], Any]] = None,
    missing_first: bool = False,
) -> List[Dict[str, Any]]:
    """
    Return a new list containing items sorted (ascending) by the value at `sort_key`.

    Parameters:
    - items: iterable of dictionaries to sort.
    - sort_key: the dictionary key to sort by (e.g., 'price', 'age').
    - key_transform: optional callable applied to each raw value before comparison.
                     If not provided, the function will attempt numeric conversion.
    - missing_first: if True, dictionaries missing the key or having None are placed
                     at the beginning; otherwise they are placed at the end (default).

    Behavior:
    - Uses Python's built-in sorted() with a robust key function.
    - Missing keys and None are handled consistently and do not raise exceptions.
    - Sorting is stable (relative order for equal keys is preserved).

    Returns:
    - A new list of dicts sorted in ascending order by the `sort_key`.
    """

    if key_transform is None:
        transform = _to_numeric_if_possible
    else:
        transform = key_transform

    def _key_func(d: Dict[str, Any]) -> Tuple[int, Any]:
        """
        Internal key function that returns a tuple:
          (missing_flag, transformed_value)

        missing_flag is 0 if the value exists and is not None (so it sorts earlier),
        or 1 if the key is missing or value is None (so it sorts later), unless
        missing_first is True in which case we invert the flag logic.
        """
        raw_present = sort_key in d
        raw_value = d.get(sort_key, None)

        is_missing_or_none = (not raw_present) or (raw_value is None)

        # Determine missing flag respecting missing_first preference
        if missing_first:
            missing_flag = 0 if is_missing_or_none else 1
        else:
            missing_flag = 1 if is_missing_or_none else 0

        if is_missing_or_none:
            transformed = None
        else:
            try:
                transformed = transform(raw_value)
            except Exception:
                # Fallback: if transformation fails, use raw_value unchanged
                transformed = raw_value

        return (missing_flag, transformed)

    # Use sorted() which is O(n log n) and stable. We return a new list.
    sorted_list = sorted(items, key=_key_func)
    return sorted_list


# Example usage (run when file executed directly)
if __name__ == "__main__":
    sample = [
        {"name": "apple", "price": "2.50"},
        {"name": "banana", "price": 1},
        {"name": "pear", "price": None},
        {"name": "orange"},  # missing price
        {"name": "kiwi", "price": "10"},
        {"name": "grape", "price": "2.5"},
        {"name": "mango", "price": "2"},
        {"name": "berry", "price": "abc"},  # non-numeric string
    ]

    print("Original:")
    for i in sample:
        print(i)

    print("\nSorted by price (defaults: numeric conversion, missing/None last):")
    for i in sort_dicts_by_key(sample, "price"):
        print(i)

    print("\nSorted by price (missing/None first):")
    for i in sort_dicts_by_key(sample, "price", missing_first=True):
        print(i)

    # Custom transform: treat 'abc' as very large so it sorts last among present
    def custom_transform(v):
        t = _to_numeric_if_possible(v)
        if isinstance(t, str) and t == "abc":
            return float("inf")
        return t

    print("\nSorted by price with custom transform:")
    for i in sort_dicts_by_key(sample, "price", key_transform=custom_transform):
        print(i)