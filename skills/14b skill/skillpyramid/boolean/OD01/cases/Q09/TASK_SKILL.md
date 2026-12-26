# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Promotion Selection based on customer order facts (a-f) and three ordered conditions mapping to four possible promotions.

## Possible Strategies
Evaluate three ordered conditions using the six provided facts (a-f), selecting the first true condition. If none are true, use the default "No promotion". Conditions are inferred from historical patterns:
1. **Condition 1**: a (first order) AND b (member) → "Double points"
2. **Condition 2**: c (app) AND d (subtotal ≥ 200) → "CNY 20 off"
3. **Condition 3**: e (store-brand item) AND f (weekend) → "Free shipping"

## Retrieved Lessons
- From **OD-od01-h13**: "CNY 20 off" requires `c` (app) AND `d` (subtotal ≥ 200). If false, evaluate next condition.
- From **OD-od01-h09**: "Double points" may require `a` (first order) AND `b` (member). If false, check other conditions.
- From **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in strict order. Default is "No promotion" only if all conditions are false.

## Execution Checklist
1. **Parse Facts**:
   - a = true (prior_completed_orders = 0)
   - b = false (membership_status = "Regular customer")
   - c = true (order_channel = "App")
   - d = false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e = true (product_brands = "Includes a store-brand item")
   - f = true (order_day = "Saturday")

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if `a` AND `b` are true. Here, `a` is true but `b` is false → **Condition 1 is false**.
   - **Condition 2**: Check if `c` AND `d` are true. Here, `c` is true but `d` is false → **Condition 2 is false**.
   - **Condition 3**: Check if `e` AND `f` are true. Here, both are true → **Condition 3 is true**.

3. **Map to Promotion**:
   - Since Condition 3 is true, apply **"Free shipping"**.

4. **Final Check**:
   - All six facts are used exactly once across conditions (a, b, c, d, e, f).
   - No conflicting conditions are evaluated after the first true condition.

## Cautions
- Ensure conditions are evaluated in strict order; do not skip conditions.
- Avoid assuming promotions apply based on partial facts (e.g., `b` alone for "Double points").
- If all conditions are false, default to "No promotion" (not applicable here).
- Historical examples (e.g., OD-od01-h19) show that promotions like "CNY 20 off" require multiple facts (e.g., `c` AND `d`), not single facts.

Current observations and environment feedback always override this skill.