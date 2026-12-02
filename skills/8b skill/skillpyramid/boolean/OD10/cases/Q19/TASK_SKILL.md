# Promotion Selection with Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating three ordered conditions in sequence and applying the first true condition's promotion. If all conditions are false, apply the default promotion.

## Possible Strategies
1. Evaluate conditions in the order: (a AND b) → (d) → (e AND f)
2. Apply "CNY 20 off" if (a AND b) is true
3. Apply "CNY 20 off" if (d) is true
4. Apply "Free shipping" if (e AND f) is true
5. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **od-od10-h03**: Apply "CNY 20 off" for new members (a and b)
- **od-od10-h13**: Prioritize app users (c) with sequential checks
- **od-od10-h16**: Use subtotal threshold (d) as a secondary condition
- **od-od10-h08**: Default to "No promotion" when all primary conditions fail

## Execution Checklist
1. **Check (a AND b)**: Customer has no prior orders (a) and is a member (b)
   - If true, apply "CNY 20 off"
2. **Check (d)**: Merchandise subtotal is at least CNY 200
   - If true, apply "CNY 20 off"
3. **Check (e AND f)**: Order includes store-brand item (e) and was placed on weekend (f)
   - If true, apply "Free shipping"
4. **Default**: If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order: (a AND b) → (d) → (e AND f)
- Default applies only if all three conditions are false
- Ensure correct mapping between conditions and promotion labels
- Feedback ruling out "Double points" confirms the first true condition was not related to membership or first-order status

Current observations and environment feedback always override this skill.