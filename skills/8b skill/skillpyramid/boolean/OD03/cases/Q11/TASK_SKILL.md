# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion by evaluating conditions in the order of priority: first order (a), subtotal threshold (d), and weekend placement (f). If none are met, default to "No promotion."

## Possible Strategies
1. Check if the order is the customer's first (condition a). If true, apply "Double points."
2. If a is false, verify the subtotal meets CNY 200 (condition d). If true, apply "CNY 20 off."
3. If d is false, confirm the order was placed on a weekend (condition f). If true, apply "Free shipping."
4. If all conditions are false, default to "No promotion."

## Retrieved Lessons
- **OD-od03-h05**: A first order (a = true) triggers "Double points" regardless of other conditions. This is the highest priority.
- **OD-od03-h20**: If the subtotal meets CNY 200 (d = true) and a is false, "CNY 20 off" is the likely promotion. However, this is secondary to a.
- **OD-od03-h17**: Weekend orders (f = true) do not guarantee "Free shipping" if other conditions like d are also true. This is the lowest priority.

## Execution Checklist
- **Check condition a**: Is this the customer's first order? (prior_completed_orders = 0)
  - If true → Select "Double points."
- **Check condition d**: Is the subtotal ≥ CNY 200? (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
  - If true → Select "CNY 20 off."
- **Check condition f**: Was the order placed on a weekend? (order_day = Saturday/Sunday)
  - If true → Select "Free shipping."
- **Default**: If all conditions are false → Select "No promotion."

## Cautions
- **Condition priority**: Always evaluate conditions in the order a → d → f. Even if multiple conditions are true, the first true condition determines the promotion.
- **Feedback conflicts**: If feedback invalidates a label (e.g., "Free shipping" is ruled out), it only eliminates that option, not others. For example, if d is true but "Free shipping" is invalid, the correct label may still be "CNY 20 off."
- **Unresolved mappings**: The exact mapping of conditions to labels (e.g., d → "CNY 20 off") is not definitively confirmed in all cases, but the framework prioritizes the first true condition.

Current observations and environment feedback always override this skill.