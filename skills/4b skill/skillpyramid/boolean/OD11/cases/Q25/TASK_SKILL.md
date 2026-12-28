# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if d (subtotal ≥ CNY 200) and e (store-brand item) are both true → apply "CNY 20 off".
2. If not, check if b (member) and c (app) are both true → apply "Double points".
3. If not, check if f (weekend) is true → apply "Free shipping".
4. If none apply, use "No promotion".

## Retrieved Lessons
- "CNY 20 off" applies when d and e are true (from cny-20-off-store-brand).
- "Double points" takes precedence over "CNY 20 off" when both conditions are met (from OD-od11-h09).
- "Free shipping" applies only if no higher-priority promotions are valid (from OD-od11-h13).

## Execution Checklist
1. Check if `d` (subtotal ≥ CNY 200) is true → 218 CNY meets threshold.
2. Check if `e` (store-brand item) is true → "Includes a store-brand item" confirms this.
3. Both d and e are true → Apply "CNY 20 off" promotion.
4. Verify no higher-priority conditions (b and c) are met → Customer is "Regular customer" (not member), order placed via "Website" (not app).
5. Confirm no weekend (f) condition applies → Order day is "Wednesday".

## Cautions
- Conditions must be evaluated in order: d and e > b and c > f.
- "CNY 20 off" only applies when both d and e are true.
- "Double points" takes precedence over "CNY 20 off" if both conditions are met.
- Current observations override all logic.