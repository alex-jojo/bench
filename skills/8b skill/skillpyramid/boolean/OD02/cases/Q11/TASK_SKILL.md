# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions evaluated against the order's attributes.

## Possible Strategies
1. Check if the order meets condition 1: (a AND b AND c) - first order, member, app
2. Check if the order meets condition 2: (d AND e) - subtotal ≥200 and store-brand item
3. Check if the order meets condition 3: f - weekend purchase
4. If all conditions fail, default to "No promotion"

## Retrieved Lessons
- Use condition order priority as defined in the framework
- "CNY 20 off" applies when (d AND e) is true
- "Free shipping" requires e or f to be true but only if earlier conditions fail
- "Double points" applies when (a AND b AND c) is true

## Execution Checklist
1. Confirm order attributes:
   - a: true (prior_completed_orders = 0)
   - b: true (membership_status = "Member")
   - c: false (order_channel = "Website")
   - d: true (subtotal = 218 ≥ 200)
   - e: true (product_brands = "Includes a store-brand item")
   - f: true (order_day = "Saturday")

2. Evaluate conditions in sequence:
   - Condition 1: (a AND b AND c) → (true AND true AND false) = false
   - Condition 2: (d AND e) → (true AND true) = true
   - Condition 3: f → true

3. Select promotion based on first true condition:
   - Condition 2 is true → apply "CNY 20 off"

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- "Free shipping" only applies if conditions 1 and 2 fail but e or f is true
- "Double points" only applies if condition 1 is true
- Default to "No promotion" only if all conditions are false