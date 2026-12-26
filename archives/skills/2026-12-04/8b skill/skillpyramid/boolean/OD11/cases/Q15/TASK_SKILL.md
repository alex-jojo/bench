# Promotion Evaluation Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the first true condition in the prioritized order of conditions.

## Possible Strategies
1. Check if the order meets condition 1: app channel (c) and store-brand item (e)
2. Check if the order meets condition 2: store-brand item (e) and weekend order (f)
3. Check if the order meets condition 3: subtotal ≥ CNY 200 (d) and first order (a)
4. Apply default promotion if all conditions fail

## Retrieved Lessons
- **od-od11-h18**: App (c) + store-brand (e) → "Double points"
- **od-od11-h07**: Store-brand (e) + weekend (f) → "Free shipping"
- **od-od11-h13**: Unmet conditions → "No promotion"
- **condition-order-prioritization-schema**: Condition evaluation order determines outcome

## Execution Checklist
1. **Check if app channel (c) and store-brand item (e) are true**:
   - Order channel is "Website" (c is false)
   - Store-brand item is true (e is true)
   - **Condition 1 not met**
2. **Check if store-brand item (e) and weekend order (f) are true**:
   - Store-brand item is true (e is true)
   - Order day is "Saturday" (f is true)
   - **Condition 2 met** → Apply "Free shipping"
3. **Check if subtotal ≥ CNY 200 (d) and first order (a) are true**:
   - Subtotal is 218 (d is true)
   - Prior orders are 2 (a is false)
   - **Condition 3 not met**
4. **Default promotion**:
   - All conditions are false → Apply "No promotion"

## Cautions
- Conditions must be evaluated in exact priority order: a > b > c > d > e > f
- "Free shipping" takes precedence over "CNY 20 off" when both e and f are true
- Default applies only if all conditions fail
- Feedback validation is required for label confirmation

Current observations and environment feedback always override this skill.