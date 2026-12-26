# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like gift wrapping and courier delivery.

## Possible Strategies
1. **Evaluate attributes**: Check `gift_wrap` and `courier` values.
2. **Conditional inclusion**:
   - Pack `e` (Decorative ribbon) if `gift_wrap`=true
   - Pack `f` (Extra cushioning pad) if `courier`=true
   - Pack `d` (Tasting sample) if `gift_wrap`=true
3. **Avoid extras**: Ensure no unneeded items are added
4. **Seal** the box only after confirming exact item counts match required rules

## Retrieved Lessons
- **Gift wrapping (gift_wrap=true)** requires `e` (ribbon) and `d` (tasting sample) based on historical patterns (R12, R16)
- **Courier delivery (courier=true)** requires `f` (padding) as per R02 and R12
- **No other items** are required for this profile (birthday=false, first_order=false, member=false)

## Execution Checklist
- **Check attributes**: Confirm `gift_wrap=true` and `courier=true`
- **Pack required items**:
  - Call `pack("e")` for decorative ribbon
  - Call `pack("f")` for extra cushioning pad
  - Call `pack("d")` for tasting sample
- **Verify counts**: Ensure exactly one unit of each required item
- **Seal box**: Call `seal()` after confirming correct contents

## Cautions
- **No other items** should be added (e.g., avoid `a`, `b`, `c`, `x`, `y`)
- **Exact counts** are critical: only one unit of each required item
- **Seal only after** confirming all required items are included
- **Do not use** this strategy for profiles with different attribute combinations

Current observations and environment feedback always override this skill.