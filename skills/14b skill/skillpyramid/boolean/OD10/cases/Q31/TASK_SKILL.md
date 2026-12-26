# Structured Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on the first true condition.

## Possible Strategies
1. Parse order details into binary facts (a-f): 
   - a = prior_completed_orders == 0 (True)
   - b = membership_status == "Member" (True)
   - c = order_channel == "App" (True)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (False)
   - e = product_brands includes store-brand item (True)
   - f = order_day is Saturday/Sunday (True)

2. Evaluate conditions in order using fact combinations:
   - Condition 1: e AND f (store-brand item + weekend order)
   - Condition 2: a AND b (first order + membership)
   - Condition 3: c AND d (app order + subtotal ≥ 200)

3. Select the first true condition's promotion:
   - If Condition 1 is true: "CNY 20 off" or "Free shipping"
   - If Condition 2 is true: "Double points"
   - If Condition 3 is true: "Free shipping"
   - Default: "No promotion"

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions. Ensure conditions use all six facts without overlap and follow strict evaluation order.
- **OD-od10-h02**: When e (store-brand item) and f (weekend order) are true, prioritize promotions tied to these facts (e.g., "CNY 20 off" or "Free shipping") over "Double points".
- **OD-od10-h09**: Conditions like a AND b (first order + membership) may trigger "Double points" if true, but e AND f (store-brand + weekend) often takes precedence in observed cases.
- **OD-od10-h16**: If d (subtotal ≥ 200) and e (store-brand item) are true, "CNY 20 off" is applied, but in this case d is false.

## Execution Checklist
1. **Fact Mapping**: Confirm all six facts (a-f) are used exactly once across the three conditions.
2. **Condition Evaluation Order**:
   - Check Condition 1: e AND f (store-brand item + weekend order) → True
   - If Condition 1 is true, apply "CNY 20 off" or "Free shipping" (priority to e/f).
   - If Condition 1 is false, check Condition 2: a AND b (first order + membership) → True
   - If Condition 2 is true, apply "Double points".
   - If Condition 2 is false, check Condition 3: c AND d (app order + subtotal ≥ 200) → False
   - If all conditions are false, apply "No promotion".
3. **Promotion Mapping**: Ensure promotions are mutually exclusive and evaluation order determines priority (e/f > a/b > c/d).

## Cautions
- Ensure conditions use all six facts without overlap and follow strict evaluation order.
- Verify that the first true condition (in sequence) matches the applied promotion.
- If e and f are true, prioritize promotions tied to these facts over "Double points" (a/b) unless explicitly ordered otherwise.
- Confirm that the default "No promotion" applies only when all conditions are false.

Current observations and environment feedback always override this skill.