# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order is a first-order (a = true). If true, apply "Double points".
2. If not, check if the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e). If both true, apply "Free shipping".
3. If not, check if the order was placed on Saturday or Sunday (f). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **First-order (a)**: If true, promotion is "Double points" (OD-od03-h14).
- **Subtotal + store-brand item (d and e)**: If true, promotion is "Free shipping" (OD-od03-h15).
- **Weekend placement (f)**: If true, promotion is "CNY 20 off" (OD-od03-h11).
- **Default**: "No promotion" when all conditions fail (OD-od03-h07).

## Execution Checklist
1. **Check first-order status (a)**:
   - If `prior_completed_orders == 0` → Apply "Double points".
   - Else, proceed to next condition.
2. **Check subtotal and store-brand item (d and e)**:
   - If `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` **and** `product_brands == "Includes a store-brand item"` → Apply "Free shipping".
   - Else, proceed to next condition.
3. **Check weekend placement (f)**:
   - If `order_day == "Saturday"` **or** `order_day == "Sunday"` → Apply "CNY 20 off".
   - Else, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order: a → (d and e) → f.
- Each of the six facts (a, b, c, d, e, f) must be used exactly once across the three conditions.
- If the first condition (a) is true, subsequent conditions (d and e, f) are not evaluated.
- Feedback overrides the skill; adjust based on environmental responses.