# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion based on the first true condition from an ordered evaluation of order facts.

## Possible Strategies
1. Evaluate conditions in sequence using the condition-order-evaluator.
2. Apply the promotion associated with the first true condition.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **od-od09-h13**: Prioritize store-brand (e) or weekend (f) conditions for "CNY 20 off".
- **od-od09-h06**: Use app (c) and store-brand (e) for "Double points".
- **od-od09-h16**: Evaluate conditions with prioritized order checking.

## Execution Checklist
1. **Check if the order is a first-time purchase (a)**: 
   - If true, proceed to next condition.
2. **Verify store-brand item inclusion (e) or weekend placement (f)**:
   - If true, apply "CNY 20 off".
3. **Confirm app-based order (c) or subtotal threshold (d)**:
   - If true, apply "Double points" or "Free shipping" based on priority.
4. **Default to "No promotion"** if all conditions are false.

## Cautions
- Conditions must be evaluated in exact order (a → e/f → c/d).
- "Free shipping" is only valid if no earlier conditions apply.
- Ensure the condition-order-evaluator is properly configured with the correct priority sequence.
- The default "No promotion" applies only if all three conditions are false.