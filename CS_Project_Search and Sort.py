import math
import random
import sys

def merge_sort(items, key=None):
    """Merge sort. Returns (sorted_list, number_of_comparisons)."""
    k = key or (lambda x: x)
    counter = [0]

    def merge(left, right):
        out, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            counter[0] += 1
            if k(left[i]) <= k(right[j]):
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out.extend(left[i:]); out.extend(right[j:])
        return out

    def sort(lst):
        if len(lst) <= 1:
            return lst
        mid = len(lst) // 2
        return merge(sort(lst[:mid]), sort(lst[mid:]))

    return sort(list(items)), counter[0]

def binary_search(sorted_items, target, key=None):
    k = key or (lambda x: x)
    lo, hi, comps = 0, len(sorted_items) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        comps += 1
        v = k(sorted_items[mid])
        if v == target:
            return mid, comps
        if v < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, comps

NUM_SATELLITES = 12


def generate(n=NUM_SATELLITES, seed=None):
    rng = random.Random(seed)
    numbers = rng.sample(range(100, 1000), n)
    return {f"S{num}": (rng.uniform(-5000, 5000),
                        rng.uniform(-5000, 5000),
                        rng.uniform(-5000, 5000)) for num in numbers}

def distance_km(sats, a, b):
    return math.dist(sats[a], sats[b])

def rows_from(sats, current):
    return [(name, distance_km(sats, current, name)) for name in sats if name != current]

def show(rows, current, note=""):
    print(f"\nCurrent satellite: {current}")
    if note:
        print(note)
    print()
    for i, (name, km) in enumerate(rows, start=1):
        print(f"{i}. {name} - {km:,.0f}km")
    print("\nOptions:")
    print("  c  Choose different satellite")
    print("  s  Sort satellites (shortest to longest)")
    print("  f  Search for satellite")
    print("  q  Quit")

def pick_name(sats, text):
    text = text.strip().upper()
    if text.isdigit():
        text = "S" + text
    return text if text in sats else None

def search(rows, query):
    ordered, _ = merge_sort(rows, key=lambda r: r[0])
    idx, comps = binary_search(ordered, query, key=lambda r: r[0])
    return (ordered[idx] if idx >= 0 else None), comps


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].lstrip("-").isdigit() else None
    sats = generate(seed=seed)
    current = next(iter(sats))
    rows = rows_from(sats, current)
    note = ""

    while True:
        show(rows, current, note)
        note = ""
        choice = input("\n> ").strip().lower()

        if choice in ("c", "choose"):
            name = pick_name(sats, input("Enter satellite name (e.g. S123): "))
            if name is None:
                note = "That satellite does not exist."
            else:
                current = name
                rows = rows_from(sats, current)
        elif choice in ("s", "sort"):
            rows, comps = merge_sort(rows, key=lambda r: r[1])
            note = f"Sorted shortest to longest ({comps} comparisons)."
        elif choice in ("f", "search"):
            query = pick_name({r[0]: 0 for r in rows}, input("Enter satellite name to search for: "))
            if query is None:
                note = "No satellite with that name in the list."
            else:
                found, comps = search(rows, query)
                pos = rows.index(found) + 1
                note = f"Found: {found[0]} - {found[1]:,.0f}km (position {pos} in the list, {comps} comparisons)."
        elif choice in ("q", "quit"):
            print("Goodbye.")
            return
        else:
            note = "Please choose c, s, f or q."

if __name__ == "__main__":
    main()
