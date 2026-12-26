# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six facts (a-f) using logical operators (AND/OR).

## Possible Strategies
1. Parse order data into binary facts (a-f): 
   - a = First order (prior_completed_orders = 0)
   - b = Membership status is "Member"
   - c = Order placed via app
   - d = Subtotal ≥ CNY 200
   - e = Order includes store-brand item
   - f = Order placed on weekend (Saturday/Sunday)

2. Evaluate conditions in sequence using fact combinations. Based on retrieved skills, likely conditions are:
   - Condition 1: a AND b (first order and member)
   - Condition 2: c AND d (app and subtotal ≥200)
   - Condition 3: e AND f (store-brand and weekend)

3. Select the first true condition or default if none apply.

## Retrieved Lessons
- From `structured-promotion-evaluation`: Conditions must use all six facts without overlap, and evaluation order determines promotion priority.
- From `OD-od10-h16`: When d (subtotal ≥200) and e (store-brand item) are true, "CNY 20 off" applies. However, in this case, e is false.
- From `OD-od10-h02`: When e (store-brand) and f (weekend) are true, promotions like "CNY 20 off" or "Free shipping" might apply. Here, e is false.
- From `OD-od10-h07`: If all conditions are false, the default "No promotion" applies.

## Execution Checklist
1. **Parse Facts**:
   - a: true (prior_completed_orders = 0)
   - b: true (membership_status = "Member")
   - c: true (order_channel = "App")
   - d: true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e: false (product_brands = "Third-party brands only")
   - f: true (order_day = "Saturday")

2. **Evaluate Conditions**:
   - **Condition 1**: a AND b → true (first order and member)
   - **Condition 2**: c AND d → true (app and subtotal ≥200)
   - **Condition 3**: e AND f → false (e is false)

3. **Select Promotion**:
   - The first true condition is Condition 1 (a AND b), which maps to "Double points" based on retrieved patterns (e.g., OD-od10-h02 where a was true and the promotion was "Double points").

4. **Default Handling**:
   - If all conditions were false, apply "No promotion". However, Condition 1 is true here.

## Cautions
- Ensure conditions use all six facts exactly once without overlap.
- Evaluation order determines promotion priority (e.g., "Double points" from Condition 1 overrides other conditions).
- If e were true, Condition 3 (e AND f) might trigger "Free shipping" or "CNY 20 off" depending on the mapping.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.