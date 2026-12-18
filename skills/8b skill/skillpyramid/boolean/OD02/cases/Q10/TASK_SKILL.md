# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition in the ordered evaluation of the order's facts.

## Possible Strategies
1. Evaluate the three ordered conditions using the order's facts.
2. Apply the promotion associated with the first true condition.
3. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od02-h12**: If the order contains a store-brand item (e) or was placed on a weekend (f), apply "Free shipping".
- **Promotion-CNY20off-Conditions**: If (b OR d) is true, apply "CNY 20 off".
- **OD-od02-h17**: Store-brand items (e) rule out "No promotion" as a valid option.

## Execution Checklist
1. **Check store-brand item (e) and weekend placement (f)**: Both are true in this order.
   - **Condition 1**: (e OR f) → True → Apply "Free shipping".
2. **Verify condition order**: Conditions are evaluated in sequence, and the first true condition determines the promotion.
3. **Exclude invalid options**: "No promotion" is not applicable here due to e being true.
4. **Validate against feedback**: Confirm "Free shipping" aligns with the first true condition.

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- "No promotion" is only valid if all conditions are false.
- Store-brand items (e) and weekend orders (f) often overlap, ensuring "Free shipping" is prioritized.