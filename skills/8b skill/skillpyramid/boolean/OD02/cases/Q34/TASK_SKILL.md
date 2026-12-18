# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and order data.

## Possible Strategies
1. Check if the order is a first order (a), membership status (b), app placement (c), subtotal (d), store-brand item (e), or weekend placement (f).
2. Evaluate conditions in sequence: (a AND c), (b OR d), (e OR f).
3. Apply the first true condition's promotion.
4. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- Use (a AND c) for "Double points" when true.
- Apply "CNY 20 off" if (b OR d) is true.
- Use (e OR f) for "Free shipping" when true.
- Default to "No promotion" if none of the conditions are met.

## Execution Checklist
- Check if the order is a first order (a): false.
- Check if membership status is "Member" (b): true.
- Check if order was placed through app (c): false.
- Check if subtotal ≥ CNY 200 (d): true.
- Check if order includes store-brand item (e): false.
- Check if order was placed on weekend (f): false.
- Evaluate conditions in order: (a AND c) is false, (b OR d) is true → apply "CNY 20 off".

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Ensure accurate mapping of order data to facts (a, b, c, d, e, f).
- Verify that "CNY 20 off" is selected when (b OR d) is true and no higher-priority condition is met.

Current observations and environment feedback always override this skill.