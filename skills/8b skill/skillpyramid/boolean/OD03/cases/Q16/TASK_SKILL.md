# Promotion Evaluation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on evaluated conditions in a specific order, using a default fallback when all conditions fail.

## Possible Strategies
1. Check if membership status (b) is true, which triggers "Double points" as the first condition.
2. If not, check if app order (c) or subtotal ≥200 (d) is true, which triggers "CNY 20 off".
3. If neither, check if store-brand item (e) or weekend order (f) is true, which triggers "Free shipping".
4. If all conditions fail, apply "No promotion".

## Retrieved Lessons
- Conditions must be evaluated in sequence: (a OR b) → "Double points", (c OR d) → "CNY 20 off", (e OR f) → "Free shipping".
- The default "No promotion" applies only when all conditions are explicitly false.
- Membership status (b) and app order (c) are critical factors in this instance.

## Execution Checklist
1. **Check membership status (b):** "Member" → true → apply "Double points".
2. **If false:** Check app order (c) or subtotal ≥200 (d): both true → apply "CNY 20 off".
3. **If false:** Check store-brand item (e) or weekend order (f): both false → apply "No promotion".
4. **Final decision:** Based on the first true condition in order.

## Cautions
- Conditions must be evaluated strictly in sequence.
- Ensure correct mapping between conditions and promotion options.
- The presence of multiple true facts (e.g., c and d) does not override the first true condition.

Current observations and environment feedback always override this skill.