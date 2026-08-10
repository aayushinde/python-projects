# string methods = 
#
#result = len(name)
# result = name.find("o")
#result = name.rfind("q")
#name = name.capitalise()
#name = name.upper()
#name = name.lower()
# result = name.isdigit()
# result = name.isalpha()
# result = phone_number.count("-") or phone_number.replace("-", "")
#
"""
STRING METHODS QUICK REFERENCE
-------------------------------
.upper() / .lower()       → change case
.strip()                  → remove leading/trailing whitespace
.replace(old, new)        → substitute substrings
.find(sub)                → returns index of first match, -1 if not found
.count(sub)               → count non-overlapping occurrences
.split(sep)               → split into list by separator
.join(iterable)           → join list into string with separator
.startswith() / .endswith() → boolean prefix/suffix check
"""


"""
STRING METHODS — THE STORY
You have a string. You want to clean it → .strip()
You want it loud → .upper(), quiet → .lower()
You want to find something → .find() returns index, -1 if missing
You want to swap words → .replace(old, new)
You want to break it apart → .split(sep)
You want to stitch a list back → sep.join(list)
You want to count occurrences → .count(sub)
You want to check edges → .startswith(), .endswith()
"""

"""
STRING METHODS — CHEATSHEET
┌─────────────────────────────┬──────────────────────────────┐
│ Method                      │ What it does                 │
├─────────────────────────────┼──────────────────────────────┤
│ .upper() / .lower()         │ Change case                  │
│ .strip()                    │ Remove edge whitespace       │
│ .replace(old, new)          │ Swap substrings              │
│ .find(sub)                  │ Index of match or -1         │
│ .count(sub)                 │ Count occurrences            │
│ .split(sep)                 │ String → list                │
│ sep.join(list)              │ List → string                │
│ .startswith()/.endswith()   │ Check prefix/suffix          │
└─────────────────────────────┴──────────────────────────────┘
"""

"""
STRING METHODS — Q&A
Q: Make it uppercase?          A: .upper()
Q: Make it lowercase?          A: .lower()
Q: Remove extra spaces?        A: .strip()
Q: Swap a word?                A: .replace(old, new)
Q: Where is this substring?    A: .find(sub) → index or -1
Q: How many times does it appear? A: .count(sub)
Q: Break into a list?          A: .split(sep)
Q: Merge a list into string?   A: sep.join(list)
Q: Check start or end?         A: .startswith(), .endswith()
"""

"""
STRING METHODS — WATCH OUT
- .find() returns -1 if not found, NOT an error. Check for it.
- .replace() replaces ALL occurrences, not just the first.
- .split() with no argument splits on any whitespace.
- .strip() only touches edges, not middle spaces.
- .join() needs a string as separator: ",".join(list), not list.join()
- Strings are immutable — methods return new strings, originals unchanged.
"""

"""GOOD TO GO
all set for leetcode"""