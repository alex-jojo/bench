# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six facts (a-f) using logical operators (AND/OR).

## Possible Strategies
1. Parse order data into binary facts (a-f) based on the provided context.
2. Evaluate conditions in sequence, stopping at the first true condition.
3. Map the first true condition to its corresponding promotion.
4. If all conditions are false, apply the default promotion ("No promotion").

## Retrieved Lessons
- **structured-promotion-evaluation**: Conditions must use all six facts without overlap, and the first true condition determines the outcome.
- **structured-promotion-evaluation-pattern**: Conditions must be logically disjoint and evaluated in a specific order to prioritize promotions.
- **OD-od10-h02**: Store-brand item and weekend order (e AND f) may map to "CNY 20 off" or "Free shipping".
- **OD-od10-h09**: App order (c) and store-brand item (e) with weekend (f) may trigger promotions, but requires checking condition order.
- **OD-od10-h18**: Subtotal ≥ CNY 200 (d) and app order (c) may map to "Free shipping".

## Execution Checklist
1. **Parse Facts**:
   - a = First order? (prior_completed_orders = 0 → false)
   - b = Membership status = "Member"? (membership_status = "Regular customer" → false)
   - c = Order placed via app? (order_channel = "App" → true)
   - d = Subtotal ≥ CNY 200? (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true)
   - e = Includes store-brand item? (product_brands = "Includes a store-brand item" → true)
   - f = Order placed on weekend? (order_day = "Saturday" → true)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: (c AND d) → true (App and subtotal ≥ 200)
   - **Condition 2**: (e AND f) → true (Store-brand item and weekend)
   - **Condition 3**: (a OR b) → false (First order = false, membership = false)

3. **Select Promotion**:
   - The first true condition is (c AND d), which maps to **"Free shipping"** based on examples (e.g., OD-od10-h18).

4. **Default Handling**:
   - If all conditions were false, apply **"No promotion"**.

## Cautions
- Ensure the conditions are evaluated in the correct order as defined by the task (not assumed).
- Avoid assuming fact-to-promotion mappings not explicitly stated in the task or examples.
- Confirm that all six facts are used exactly once across the three conditions.
- Membership status must be interpreted as "Member" vs. "Regular customer" correctly.

Current observations and environment feedback always override this skill.