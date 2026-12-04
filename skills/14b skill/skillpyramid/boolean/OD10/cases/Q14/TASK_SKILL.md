# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based promotion selection for checkout based on order facts (a-f) and condition prioritization.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f) with each fact used exactly once across conditions. Apply the first true condition, defaulting to "No promotion" if all conditions fail.

## Retrieved Lessons
- **OD-od10-h15** confirms that `a AND d` (first order + subtotal ≥ CNY 200) triggers "Double points".
- **OD-od10-h03** and **OD-od10-h11** indicate that `e AND d` (store-brand item + subtotal ≥ CNY 200) maps to "CNY 20 off".
- **OD-od10-h10** emphasizes that `d` (subtotal ≥ CNY 200) is a critical gatekeeper for promotions.

## Execution Checklist
1. **Parse order data** into the six defined facts:
   - a = prior_completed_orders == 0
   - b = membership_status == "Member"
   - c = order_channel == "App"
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
   - e = product_brands includes store-brand item
   - f = order_day is Saturday or Sunday

2. **Construct three conditions** using all six facts exactly once:
   - Condition 1: `a AND d` → "Double points"
   - Condition 2: `e AND d` → "CNY 20 off"
   - Condition 3: `c AND f` → "Free shipping"

3. **Evaluate conditions in order**:
   - If Condition 1 is true (a and d), apply "Double points".
   - Else if Condition 2 is true (e and d), apply "CNY 20 off".
   - Else if Condition 3 is true (c and f), apply "Free shipping".
   - Else, default to "No promotion".

4. **Map conditions to promotions** based on the above associations.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Maintain strict evaluation order of conditions.
- Avoid assuming fact relationships not explicitly stated.
- If `d` (subtotal ≥ CNY 200) is false, promotions like "CNY 20 off" or "Double points" are invalid, regardless of other facts.

Current observations and environment feedback always override this skill.