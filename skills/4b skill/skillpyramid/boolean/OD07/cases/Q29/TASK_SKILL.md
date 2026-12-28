# Promotion Decision Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order is a first order (a = true) → "CNY 20 off"
2. If not, check if the customer is a member (b = true) → "CNY 20 off"
3. If not, check if the order was placed via the app (c = true) → "CNY 20 off"
4. If not, check if the subtotal ≥ CNY 200 (d = true) → "Free shipping"
5. If not, check if the order includes a store-brand item (e = true) → "CNY 20 off"
6. If not, check if the order was placed on Saturday/Sunday (f = true) → "Free shipping"
7. If none apply, default to "No promotion"

## Retrieved Lessons
- **First-order customers (a = true)** always get "CNY 20 off" (OD-od07-h09)
- **Saturday/Sunday orders (f = true)** get "Free shipping" when no higher-priority conditions apply (OD-od07-h14)
- **Subtotal ≥ CNY 200 (d = true)** triggers "Free shipping" if no higher-priority conditions apply (OD-od07-h02)
- **Store-brand items (e = true)** do not independently trigger promotions unless paired with other conditions (OD-od07-h14)

## Execution Checklist
1. Check if `prior_completed_orders == 0` (a = true) → "CNY 20 off"
2. Else, check if `membership_status == "Member"` (b = true) → "CNY 20 off"
3. Else, check if `order_channel == "App"` (c = true) → "CNY 20 off"
4. Else, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d = true) → "Free shipping"
5. Else, check if `product_brands == "Includes a store-brand item"` (e = true) → "CNY 20 off"
6. Else, check if `order_day == "Saturday"` or `order_day == "Sunday"` (f = true) → "Free shipping"
7. Else, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Conflicting facts (e.g., a and d both true) prioritize the first condition
- "CNY 20 off" applies to a, b, c, or e when no higher-priority conditions are met
- "Free shipping" applies to d or f when no higher-priority conditions are met
- "No promotion" is the default when all conditions are false
- Always verify that all six facts (a, b, c, d, e, f) are used exactly once across conditions