# string indexing = accesing elements of a sequence using [] (index operator)
#            [start : end : step]
#
#
#
#
credit_number = "1234-5678-8760"

# print(credit number [0])
# print(credit number [:9])
# print(credit number [5:9])
# print(credit number [5:])
# print(credit number [-1])
# print(credit number [::3])





"""
INDEXING QUICK REFERENCE
--------------------------
s[0]       → first character (0-based)
s[-1]      → last character
s[a:b]     → slice from index a up to (not including) b
s[a:b:step]→ slice with step
len(s)     → total length; valid indices are 0 to len(s)-1
NOTE: s[len(s)] raises IndexError — last valid index is len(s)-1
"""

"""
INDEXING — THE STORY
Every character has an address. First one lives at 0.
Last one lives at -1, or len(s)-1.
Want a range? s[a:b] — from a, stop before b.
Want every 2nd char? s[::2]
Want it reversed? s[::-1]
Knock on s[len(s)]? Python throws IndexError. Don't do it.
"""

"""
INDEXING — CHEATSHEET
┌──────────────┬─────────────────────────────────┐
│ Syntax       │ Meaning                         │
├──────────────┼─────────────────────────────────┤
│ s[0]         │ First character                 │
│ s[-1]        │ Last character                  │
│ s[a:b]       │ Slice a to b (b excluded)       │
│ s[::2]       │ Every 2nd character             │
│ s[::-1]      │ Reversed string                 │
│ len(s)       │ Total length                    │
│ s[len(s)]    │ IndexError — never do this      │
└──────────────┴─────────────────────────────────┘
"""

"""
INDEXING — Q&A
Q: First character?            A: s[0]
Q: Last character?             A: s[-1]
Q: Substring from a to b?      A: s[a:b]  (b not included)
Q: Every 2nd character?        A: s[::2]
Q: Reverse the string?         A: s[::-1]
Q: Total length?               A: len(s)
Q: Last valid index?           A: len(s)-1  (not len(s))
"""

"""
INDEXING — WATCH OUT
- Indexing starts at 0, not 1. s[1] is the SECOND character.
- s[len(s)] → IndexError. Last valid index is len(s)-1.
- s[-1] is the last character, s[-2] is second to last.
- Slicing s[a:b] never includes index b.
- s[::] returns a full copy. s[::-1] reverses it.
- Out-of-range slices don't error — they just return what's available.
"""

"""GOOD TO GO
all set for leetcode"""