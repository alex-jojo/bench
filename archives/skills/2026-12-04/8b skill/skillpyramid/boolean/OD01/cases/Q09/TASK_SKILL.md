# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Promotion Selection: Evaluate order attributes to determine the applicable promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"].

## Possible Strategies
1. Check if the order includes a store-brand item (e) first, as it has the highest priority.
2. If e is false, verify if the subtotal meets the CNY 200 threshold (d).
3. If both e and d are false, confirm if the order was placed on a weekend (f).
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **cny-20-off-condition-check**: Sequential evaluation of store-brand item (e), subtotal threshold (d), and weekend order (f) conditions.
- **od-od01-h20**: Prioritizes membership status (b) and subtotal (d) over weekend conditions (f).
- **od-od01-h16**: Reusable framework for evaluating e → d → f condition order.

## Execution Checklist
1. **Check store-brand item (e)**: The order includes a store-brand item → **True**.
   - Apply "CNY 20 off" promotion (condition e is met first).
2. **Verify subtotal (d)**: Subtotal is 86 CNY < 200 → **False** (no override).
3. **Confirm weekend (f)**: Order placed on Saturday → **True** (but e already triggered promotion).
4. **Default**: All conditions false → "No promotion" (only if e/d/f all false).

## Cautions
- Conditions must be evaluated in strict order (e → d → f).
- "Double points" requires both first-order (a) and membership (b) which are not met here.
- "Free shipping" is not part of the current condition evaluation sequence.
- Default to "No promotion" only when all three conditions (e, d, f) are false.

Current observations and environment feedback always override this skill.