# Promotion Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate conditions in sequence to determine the applicable promotion based on customer and order attributes.

## Possible Strategies
1. Parse order data to extract relevant facts (a-f).
2. Evaluate conditions in the priority order: membership (b) > app (c) > subtotal (d).
3. If none of the first three conditions are met, check for store-brand (e) and weekend (f) conditions.
4. Use "No promotion" as the default if all conditions are false.

## Retrieved Lessons
- **Condition-evaluation-cny20off**: Prioritizes membership (b), app (c), and subtotal (d) for "CNY 20 off".
- **OD-od12-h08**: Checks first-order (a) and membership (b) for "Double points".
- **OD-od12-h10**: Evaluates store-brand (e) and weekend (f) for "Free shipping".

## Execution Checklist
1. **Check Membership (b)**: Membership status is "Regular customer" → **false**.
2. **Check App (c)**: Order placed through the app → **true**. Apply "CNY 20 off".
3. **Verify Subtotal (d)**: Subtotal is CNY 218 ≥ CNY 200 → **true** (but not needed if app condition is met).
4. **Check Store-Brand (e)**: Includes store-brand item → **true** (only relevant if prior conditions fail).
5. **Check Weekend (f)**: Order placed on Saturday → **true** (only relevant if prior conditions fail).
6. **Default**: If all conditions fail, use "No promotion".

## Cautions
- Conditions must be evaluated in strict order: `b` > `c` > `d` > `e` > `f`.
- Store-brand (e) and weekend (f) conditions only override if prior conditions (b/c/d) are false.
- Ensure accurate parsing of order data to identify relevant facts.

Current observations and environment feedback always override this skill.