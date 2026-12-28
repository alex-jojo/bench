# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assess the applicable promotion based on order-specific conditions evaluated in sequence. The first true condition determines the promotion, with "No promotion" as the default if none apply.

## Possible Strategies
1. Check if the order is placed on Saturday/Sunday (f). If true, apply "Free shipping".
2. If not, check if the order is via app (c) and subtotal ≥ 200 (d). If true, apply "Free shipping".
3. If not, check if the order includes a store-brand item (e). If true, apply "Double points".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od08-h07**: Apply "Free shipping" when order is placed on Saturday/Sunday (f).
- **OD-od08-h03**: Apply "Free shipping" when subtotal ≥ 200 (d) and order not placed via app (¬c).
- **OD-od08-h18**: Apply "CNY 20 off" when order is placed on Saturday (f), but only if no other conditions are met.

## Execution Checklist
1. **Check condition f (Saturday/Sunday)**:  
   - If true → Apply "Free shipping".
   - If false → Proceed to next condition.
2. **Check condition c and d (app and subtotal ≥ 200)**:  
   - If true → Apply "Free shipping".
   - If false → Proceed to next condition.
3. **Check condition e (store-brand item)**:  
   - If true → Apply "Double points".
   - If false → Proceed to next condition.
4. **Default**: Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence. Overlapping facts (e.g., f and c) require careful fact assignment.
- If multiple conditions could apply, the first true condition in the sequence takes precedence.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Environment feedback always overrides the skill's logic.