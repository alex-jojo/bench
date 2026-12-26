# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) to select the first applicable promotion from four options.

## Possible Strategies
1. Map the six facts (a-f) to three non-overlapping conditions.
2. Check conditions in sequence, applying the first true condition.
3. If none apply, use the default "No promotion".

## Retrieved Lessons
- **promotion-rule-evaluation**: Ensure all six facts are used exactly once across conditions. Conditions must be evaluated in sequence.
- **OD-od04-h17**: Conditions may include combinations like `a AND b` (first order + member), `c AND e` (app + store-brand), `d AND f` (subtotal ≥ 200 + weekend).
- **OD-od04-h14**: A condition `d AND e` (subtotal ≥ 200 + store-brand) maps to "Double points".

## Execution Checklist
1. **Facts Check**:
   - a: `prior_completed_orders == 0` → **True**
   - b: `membership_status == "Member"` → **True**
   - c: `order_channel == "App"` → **False** (channel is "Website")
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **False** (86 CNY)
   - e: `product_brands == "Includes a store-brand item"` → **True**
   - f: `order_day == "Saturday" OR "Sunday"` → **False** (Wednesday)

2. **Condition Evaluation**:
   - **Condition 1**: Likely `a AND b` (first order + member) → **True**
   - **Condition 2**: Likely `c AND e` (app + store-brand) → **False** (c is false)
   - **Condition 3**: Likely `d OR f` (subtotal ≥ 200 or weekend) → **False**

3. **Promotion Mapping**:
   - If **Condition 1** is true → Apply **"Double points"** (as per OD-od04-h14's logic for similar conditions).

4. **Default**: If all conditions fail → "No promotion".

## Cautions
- Ensure all six facts are used across conditions (no overlaps or omissions).
- Verify the exact promotion mapping for each condition (e.g., "Double points" may be tied to `a AND b` in this instance).
- If conditions are not explicitly defined, prioritize the most likely mapping based on historical patterns (e.g., `a AND b` → "Double points").

Current observations and environment feedback always override this skill.