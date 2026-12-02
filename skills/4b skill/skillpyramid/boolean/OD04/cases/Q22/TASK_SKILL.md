# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the customer's first order (a) is true. If yes, apply "Double points".
2. If not, check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f). If both are true, apply "Free shipping".
3. If neither of the above, check if the subtotal is at least CNY 200 (d). If true, apply "CNY 20 off".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h07**: Applies "Free shipping" when e and f are true.
- **OD-od04-h11**: Applies "Free shipping" when e and f are true and no higher-priority conditions apply.
- **OD-od04-h08**: Applies "Double points" for first-order status (a) and membership (b).

## Execution Checklist
1. **Check first-order status (a)**: The customer has 2 prior orders → a is false.
2. **Check store-brand item (e) and weekend placement (f)**: e = true, f = true → both conditions met.
3. **Apply "Free shipping"** as the second condition is satisfied.

## Cautions
- Ensure conditions are evaluated in the correct order (a → e & f → d → default).
- Verify that all six facts (a, b, c, d, e, f) are used exactly once across conditions and default.
- The default "No promotion" applies only when none of the conditions are met.