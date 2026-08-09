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
