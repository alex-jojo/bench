# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's attributes by evaluating conditions in sequence and using the default if all conditions fail.

## Possible Strategies
Evaluate conditions in the priority order: membership status (b) > app placement (c) or subtotal (d) > store-brand item (e) or weekend order (f). Apply the first true condition; default to "No promotion" if all are false.

## Retrieved Lessons
- Use the shared condition-evaluation-cny20off logic for prioritizing b, c, and d.
- Check for "Double points" only if the customer's first order (a) and membership (b) are both true.
- Apply "Free shipping" if store-brand (e) or weekend (f) conditions are met after CNY 20 off logic.

## Execution Checklist
1. **Check Membership (b):** If true, apply "Double points".
2. **Check App (c) or Subtotal (d):** If either is true, apply "CNY 20 off".
3. **Check Store-Brand (e) or Weekend (f):** If either is true, apply "Free shipping".
4. **Default:** If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict priority order: b > c/d > e/f.
- Store-brand (e) and weekend (f) are only evaluated after CNY 20 off logic.
- Ensure the default "No promotion" is used when all conditions fail.

Current observations and environment feedback always override this skill.