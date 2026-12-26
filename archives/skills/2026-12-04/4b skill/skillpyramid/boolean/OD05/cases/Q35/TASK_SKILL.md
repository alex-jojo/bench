# Promotion Selection Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes evaluated in sequence: first order status, then membership and app usage, followed by subtotal or store-brand item. Apply the first true condition; otherwise, use the default.

## Possible Strategies
Evaluate the order against the three conditions in order: 
1. First order (a) 
2. Membership and app usage (b and c) 
3. Subtotal ≥ CNY 200 or store-brand item (d or e) 
If none apply, use the default "No promotion".

## Retrieved Lessons
- **OD-od05-h05**: If the order meets **d (subtotal ≥ CNY 200)** and **f (Saturday)**, apply **"Free shipping"**. 
- **OD-od05-h03**: If the subtotal is ≥ CNY 200 (**d**), apply **"CNY 20 off"** before checking membership status (**b**).
- **OD-od05-h17**: If all three conditions are false, the default **"No promotion"** is applied.

## Execution Checklist
1. **Check first order status (a)**: 
   - If true, apply "Double points".
   - Else, proceed to next condition.
2. **Check membership and app usage (b and c)**: 
   - If true, apply "Double points".
   - Else, proceed to next condition.
3. **Check subtotal or store-brand item (d or e)**: 
   - If true, apply "CNY 20 off".
   - Else, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order: a → (b and c) → (d or e).
- Verify that all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- If the order was placed on Saturday (f), it may influence the promotion if included in the conditions, but in this framework, it is not part of the three conditions.
- Current observations and environment feedback always override this skill.