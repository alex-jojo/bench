# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied at checkout based on order attributes, evaluating three conditions in sequence and applying the first true one.

## Possible Strategies
1. Check if the order is a first order (a) and includes a store-brand item (e) → "Double points".
2. If not, check if the subtotal meets the threshold (d) and the order is placed on a weekend (f) → "Free shipping".
3. If not, check if the membership status (b) or order channel (c) applies → "No promotion".
4. If none of the conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **OD-od03-h14**: First order (a) and store-brand item (e) → "Double points".
- **OD-od03-h15**: Subtotal ≥ CNY 200 (d) and store-brand item (e) → "Free shipping".
- **OD-od03-h11**: Weekend (f) → "Free shipping".

## Execution Checklist
1. **Check if (a and e) is true**:
   - a = first order (prior_completed_orders = 0)
   - e = store-brand item (product_brands = "Includes a store-brand item")
   - If true, apply **"Double points"**.
2. **Else, check if (d and f) is true**:
   - d = subtotal ≥ CNY 200 (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - f = weekend (order_day = "Saturday")
   - If true, apply **"Free shipping"**.
3. **Else, check if (b or c) is true**:
   - b = membership status is "Member" (membership_status = "Member")
   - c = order placed through app (order_channel = "Website")
   - If true, apply **"No promotion"**.
4. **Else, apply default**:
   - If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Prioritize the first true condition in the sequence.
- Current observations and environment feedback always override this skill.