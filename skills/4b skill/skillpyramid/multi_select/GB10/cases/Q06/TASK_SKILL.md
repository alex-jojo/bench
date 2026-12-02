# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (member, gift_wrap) and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes to identify required items:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true
     - x (Brand sticker) if member is true
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Always required items**: a (Tea), b (Cookies) [from gift-packing-by-attributes]
- **Conditional requirements**: e and f for gift_wrap, x for member [from gift-packing-by-attributes]
- **Exclusions**: c (Birthday card), d (Tasting sample), y (Coaster) [from multi-select-gb10-r10]

## Execution Checklist
1. **Check order attributes**:
   - `gift_wrap` is true → pack e and f
   - `member` is true → pack x
   - `birthday` is false → do not pack c
   - `courier` is false → do not pack d
   - `first_order` is false → do not pack y
2. **Pack items**:
   - `pack(a)`
   - `pack(b)`
   - `pack(e)`
   - `pack(f)`
   - `pack(x)`
3. **Seal the box**:
   - Confirm box contains exactly one unit of a, b, e, f, x
   - No other items are present
   - Call `seal()` only after verification

## Cautions
- Avoid packing items not explicitly required by attribute conditions (e.g., d, y).
- Verify that all required items are present and no extras are included.
- If sealing fails, recheck the box contents and ensure all required items are packed once.
- Current environment feedback always overrides this skill.