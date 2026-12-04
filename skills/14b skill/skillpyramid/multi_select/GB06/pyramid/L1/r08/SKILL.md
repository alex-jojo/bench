---
name: multi-select-gb06-r08
description: |
  Gift Box Packing with Conditional Inclusion Logic
---

# Gift Box Packing with Conditional Inclusion

## Purpose
Pack a gift box using atomic rules for item inclusion based on order attributes, ensuring compliance with validated conditional logic.

## When to Use
When processing an order with specific attributes (`birthday`, `gift_wrap`, `first_order`, `courier`) that determine required items.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)
- [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: atomic rules for required items]

## Workflow
1. **Determine Required Items**  
   Use the `conditional-item-inclusion` skill to evaluate which items must be packed based on the current order's attributes. This includes:  
   - `c` (Birthday card) if `birthday` is true  
   - `e` (Decorative ribbon) if `gift_wrap` is true  
   - `f` (Extra cushioning pad) if `courier` is true  
   - `a` (Tea) and `b` (Cookies) if `first_order` is true  

2. **Pack Items**  
   Execute `pack(item)` for each required item identified in step 1.  
   - **Note**: Items like `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) are excluded unless explicitly validated by additional rules (not included in this skill).

3. **Seal the Box**  
   Call `seal()` only when the box contains exactly one unit of every required item and no extraneous items.

## Verification
- Confirm the box contains only items explicitly required by the `conditional-item-inclusion` rules.  
- Ensure no unvalidated items (e.g., `d`, `x`, `y`) are included.  
- Verify that sealing occurs only after all required items are packed.

## Constraints / Guardrails
- This skill assumes `conditional-item-inclusion` provides accurate rules for required items.  
- Items not covered by the conditional rules (e.g., `d`, `x`, `y`) are excluded by default.  
- This skill does not handle edge cases requiring attribute combinations beyond the atomic rules.

## Output
A sealed gift box containing exactly one unit of every item required by the `conditional-item-inclusion` rules for the current order.
