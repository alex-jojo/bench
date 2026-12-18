# Promotion Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three conditions in sequence using the six facts (a-f), applying the first true condition's label or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Check if the customer has no prior orders (a) and is a member (b). If true, apply "Double points".
2. If not, check if the order was placed via the app (c) and subtotal ≥200 (d). If true, apply "CNY 20 off".
3. If not, check if the order includes a store-brand item (e) or was placed on a weekend (f). If true, apply "Free shipping".
4. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- When a and b are true, "Double points" is prioritized over other promotions.
- Conditions involving app (c) and subtotal (d) map to "CNY 20 off" when both are true.
- Store-brand items (e) or weekend orders (f) trigger "Free shipping" if evaluated before other conditions.
- Feedback invalidates specific labels, narrowing possible options but not always confirming the exact condition order.

## Execution Checklist
- Verify the customer has no prior orders (a): False (prior orders = 2)
- Check membership status (b): False ("Regular customer")
- Confirm order placement method (c): False (Website)
- Validate subtotal threshold (d): True (218 CNY)
- Detect store-brand items (e): False (Third-party brands only)
- Identify weekend orders (f): False (Wednesday)

Evaluate conditions in order:
1. (a AND b) → False
2. (c AND d) → False (c is false)
3. (e OR f) → False

All conditions false → Apply default "No promotion".

## Cautions
- Condition priority order is critical but not explicitly defined in observations.
- Membership status must be "Member" (not "Regular customer") for condition b to apply.
- Subtotal threshold (d) is CNY 200 or more.
- Store-brand items (e) and weekend orders (f) may override other conditions if evaluated first.

Current observations and environment feedback always override this skill.