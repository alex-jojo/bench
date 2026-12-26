# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If both true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If both true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritizes "Double points" when any of the three conditions (e, b+d, a+c) are met.
- **OD-od08-h19**: Applies "Free shipping" when both d and e are true, but only after checking "Double points" conditions.
- **OD-od08-h07**: Applies "Free shipping" on Saturday (f) if no higher-priority promotions apply.

## Execution Checklist
1. **Check if e (store-brand item) is true**: The order includes a store-brand item → **true**. Apply "Double points".
2. **Verify no conflicting promotions**: Since e is true, no further checks are needed. "Double points" is the first valid condition.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c).
- "Double points" takes precedence over other promotions (e.g., "Free shipping" on Saturday).
- Always confirm the first true condition before applying any promotion.
- If the order day (Saturday) is true but no higher-priority conditions apply, "Free shipping" may be considered, but "Double points" is already applied here.

Current observations and environment feedback always override this skill.