# Promotion-Evaluation-For-Store-Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Check condition 1: (a OR b) - First order or membership status
2. Check condition 2: (c AND d) - App usage and subtotal ≥ 200
3. Check condition 3: (e OR f) - Store-brand item or weekend order
4. Default to "No promotion" if none apply

## Retrieved Lessons
- Sequential-Condition-Evaluation-for-Promotions: Ensures facts are used exactly once across conditions
- OD-od08-h07: Prioritizes weekend orders (f) for free shipping
- OD-od08-h08: Uses membership status (b) for double points

## Execution Checklist
1. Check if (a OR b) is true:
   - a = false (prior orders = 2)
   - b = false (membership = "Regular customer")
   - Condition 1: false

2. Check if (c AND d) is true:
   - c = true (order channel = "App")
   - d = false (subtotal = 86 < 200)
   - Condition 2: false

3. Check if (e OR f) is true:
   - e = false (product brands = "Third-party brands only")
   - f = false (order day = "Wednesday")
   - Condition 3: false

4. All conditions false → apply default "No promotion"

## Cautions
- Ensure facts are used exactly once across conditions
- Environment feedback overrides this skill
- Verify that condition order follows the framework's specified sequence