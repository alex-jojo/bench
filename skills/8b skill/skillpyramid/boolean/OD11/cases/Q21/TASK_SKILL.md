# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on sequential condition evaluation of order attributes.

## Possible Strategies
1. Evaluate conditions in order: 
   - First condition: App usage (c) or subtotal ≥200 (d)
   - Second condition: Saturday (f) or store-brand items (e)
   - Third condition: Membership (b) or first order (a)
2. Apply the promotion corresponding to the first true condition.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **od-od11-h08**: Apply "CNY 20 off" if the first true condition is app (c) or subtotal ≥200 (d).
- **od-od11-h17**: Confirm "CNY 20 off" applies when subtotal ≥200 (d) is the first true condition.
- **od-11-h07**: Exclude "CNY 20 off" if invalid feedback is present, but no feedback is provided here.

## Execution Checklist
1. **Check First Condition**: 
   - Is the order placed via app (c)? Yes.
   - Is the subtotal ≥200 (d)? Yes.
   - **Result**: Condition 1 is true → Apply "CNY 20 off".
2. **Verify Other Conditions**: 
   - Saturday (f) is true, but condition 1 already applies.
   - Store-brand (e) is false, so condition 2 is irrelevant.
   - Membership (b) is false, and first order (a) is false, so condition 3 is irrelevant.
3. **Final Decision**: 
   - "CNY 20 off" is applied as the first true condition.

## Cautions
- Ensure conditions are evaluated in strict order (1 → 2 → 3).
- No feedback rules apply here, so "CNY 20 off" remains valid.
- Subtotal excludes shipping, which is confirmed in the order details.

Current observations and environment feedback always override this skill.