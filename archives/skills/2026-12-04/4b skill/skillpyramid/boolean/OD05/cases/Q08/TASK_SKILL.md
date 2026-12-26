# Determine Promotion Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied to an order based on the customer's attributes and order details.

## Possible Strategies
Evaluate the order's attributes in the following order: 
1. **a (First order)**: If true, apply "Double points".
2. **d (Subtotal ≥ CNY 200)**: If true, apply "CNY 20 off".
3. **f (Order placed on Saturday/Sunday)**: If true, apply "Free shipping".
If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od05-h03**: If the subtotal is ≥ CNY 200 (d), apply "CNY 20 off" **only if** the first condition (a) is false.
- **OD-od05-h04**: If the order is placed on a weekend (f), apply "Free shipping" **before** checking other conditions.
- **OD-od05-h05**: Conditions are prioritized in order: d and f take precedence over a and b.

## Execution Checklist
1. **Check if the order is a first order (a)**:
   - If true, apply **"Double points"**.
   - If false, proceed to check **d (subtotal ≥ CNY 200)**.
2. **Check if the subtotal is ≥ CNY 200 (d)**:
   - If true, apply **"CNY 20 off"**.
   - If false, proceed to check **f (Saturday/Sunday)**.
3. **Check if the order was placed on a weekend (f)**:
   - If true, apply **"Free shipping"**.
   - If false, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in strict order (a → d → f).
- "Double points" applies only if the first condition (a) is true.
- Ensure the order's attributes (e.g., product brands, order day) do not conflict with condition mappings.
- If the order includes store-brand items (e), it may influence the promotion but is only relevant if d is true.
- Current observations and environment feedback always override this skill.