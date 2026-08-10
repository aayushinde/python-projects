# format specifiers = {value:flags} format a value based on what flags arae inserted 

# .(number)f = round to that many decimal placees (fixed point)
# :(number) = allocate that many spaces 
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify 
# :^ = centre align 
# :+ = use a plus sign to indicate positive numbers
# := = place sign to tleftmost position 
# :  = insert a space before +ve numbers
# :, = comma operator
#
#
"""
FORMAT SPECIFIERS QUICK REFERENCE
-----------------------------------
f"{val:.2f}"      → 2 decimal places (float)
f"{val:,}"        → thousands separator
f"{val:10}"       → width 10, right-aligned (default for numbers)
f"{val:<10}"      → width 10, left-aligned
f"{val:>10}"      → width 10, right-aligned
f"{val:^10}"      → width 10, center-aligned
f"{val:010}"      → width 10, zero-padded
f"{val:,.2f}"     → thousands separator + 2 decimal places
"""

"""
FORMAT SPECIFIERS — THE STORY
You have a number. You want it neat.
2 decimal places → :.2f
Thousands comma → :,
Both together → :,.2f
Give it space → :10 (width 10)
Push it left → :<10, right → :>10, center → :^10
Fill gaps with zero → :010
"""

"""
FORMAT SPECIFIERS — CHEATSHEET
┌──────────────┬─────────────────────────────────┐
│ Specifier    │ Output                          │
├──────────────┼─────────────────────────────────┤
│ :.2f         │ 2 decimal places                │
│ :,           │ Thousands separator             │
│ :,.2f        │ Comma + 2 decimals              │
│ :10          │ Width 10 (right-aligned)        │
│ :<10         │ Width 10, left-aligned          │
│ :>10         │ Width 10, right-aligned         │
│ :^10         │ Width 10, centered              │
│ :010         │ Width 10, zero-padded           │
└──────────────┴─────────────────────────────────┘
"""

"""
FORMAT SPECIFIERS — Q&A
Q: 2 decimal places?           A: f"{val:.2f}"
Q: Add comma separator?        A: f"{val:,}"
Q: Both?                       A: f"{val:,.2f}"
Q: Fixed width?                A: f"{val:10}"
Q: Left align?                 A: f"{val:<10}"
Q: Right align?                A: f"{val:>10}"
Q: Center?                     A: f"{val:^10}"
Q: Zero pad?                   A: f"{val:010}"
"""

"""
FORMAT SPECIFIERS — WATCH OUT
- :.2f works on floats only. Passing a string will raise TypeError.
- :, adds comma but no decimal control — combine as :,.2f for both.
- Width specifier pads, never truncates. f"{val:3}" on 12345 → "12345".
- Zero-padding :010 only makes sense with numbers, not strings.
- Alignment (<, >, ^) needs a width value to have any effect.
"""

"""GOOD TO GO 
all set for leetcode"""