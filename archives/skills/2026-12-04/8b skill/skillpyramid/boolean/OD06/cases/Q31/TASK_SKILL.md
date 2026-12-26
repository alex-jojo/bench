# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the first true condition in a sequential evaluation of ordered conditions.

## Possible Strategies
1. Evaluate conditions in sequence using shared condition evaluation logic
2. Check if store-brand item (e) is true first
3. If app (c) and store-brand (e) are true, apply "Free shipping"
4. If Saturday (f) is true, apply "Double points"
5. If subtotal ≥ CNY 200 (d) is true, apply "Double points"
6. Use default "No promotion" if all conditions are false

## Retrieved Lessons
- When app (c) and store-brand (e) are true, apply "Free shipping"
- Store-brand item (e) takes priority in condition evaluation
- Saturday (f) and subtotal ≥ CNY 200 (d) both trigger "Double points"
- Default promotion is "No promotion" when all conditions fail

## Execution Checklist
- Check if store-brand item (e) is true: Yes
- Verify app (c) is true: Yes
- Confirm Saturday (f) is true: Yes
- Check subtotal ≥ CNY 200 (d): No
- Apply "Free shipping" for app + store-brand combination
- Ensure no other conditions override this result

## Cautions
- Conditions must be evaluated in the specified order
- "CNY 20 off" is explicitly excluded in this instance
- Default promotion only applies if all conditions fail
- Store-brand item (e) takes priority over other conditions

Current observations and environment feedback always override this skill.