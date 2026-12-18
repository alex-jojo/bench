# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions in sequence. Apply the promotion associated with the first true condition. If all conditions are false, use the default "No promotion".

## Possible Strategies
1. Check if the order meets the first condition (a = first order)
2. If not, check the second condition (e = store-brand item)
3. If not, check the third condition (f = weekend order)
4. If none are met, apply the default "No promotion"

## Retrieved Lessons
- **od-od04-h07**: Evaluates conditions in sequence (a → e → f) and applies promotions based on the first true condition.
- **od-od04-h19**: For weekend orders (f), checks the subtotal threshold (d) before applying promotions. However, this skill is not used in the current framework's condition order.
- **check-subtotal-threshold**: Validates numeric thresholds but is only referenced in condition d, which is not part of the current evaluation sequence.

## Execution Checklist
1. **Check first order (a)**: 
   - The customer has 2 prior orders → **false**
2. **Check store-brand item (e)**: 
   - Products are third-party only → **false**
3. **Check weekend order (f)**: 
   - Order placed on Saturday → **true**
4. **Apply promotion for first true condition (f)**: 
   - Based on **od-od04-h07**, weekend orders trigger "Free shipping" promotion
5. **Final Decision**: "Free shipping" is applied as it is the first true condition

## Cautions
- Ensure conditions are evaluated in the exact order: a → e → f.
- The subtotal threshold (d) is not checked for condition f in this framework.
- "Free shipping" is applied for weekend orders regardless of subtotal, per the current condition mapping.
- Default to "No promotion" only if all conditions are false.

Current observations and environment feedback always override this skill.