# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using six binary facts about the order.

## Possible Strategies
Evaluate three ordered conditions in sequence using the six facts (a-f). The first true condition determines the promotion. If no conditions are met, apply the default "No promotion".

## Retrieved Lessons
- **sequential-promotion-evaluation**: Conditions must be evaluated in strict sequence, with the first true condition determining the promotion. Each fact (a-f) is used exactly once across the three conditions.
- **OD-od01-h13**: Confirmed that "c AND d" (app + subtotal ≥ CNY 200) triggers "CNY 20 off".
- **OD-od01-h12**: Suggested that "e" (store-brand item) alone may trigger "CNY 20 off", while "d AND f" (subtotal ≥ CNY 200 + weekend) may trigger "Free shipping".
- **OD-od01-h16**: Indicated that "a AND f" (first order + weekend) may trigger "CNY 20 off".

## Execution Checklist
1. **Parse Order Facts**:
   - a: Is this the customer's first order? (prior_completed_orders = 0)
   - b: Is membership status "Member"? (Regular customer makes this false)
   - c: Was the order placed through the app?
   - d: Is merchandise subtotal ≥ CNY 200?
   - e: Does the order include a store-brand item?
   - f: Was the order placed on Saturday or Sunday?

2. **Evaluate Conditions in Sequence**:
   - **Condition 1**: If **e** (store-brand item) is true → Apply **"CNY 20 off"**.
   - **Condition 2**: If **c AND d** (app + subtotal ≥ CNY 200) is true → Apply **"Double points"**.
   - **Condition 3**: If **a AND f** (first order + weekend) is true → Apply **"Free shipping"**.
   - **Default**: If all conditions are false → Apply **"No promotion"**.

3. **Verify Input Alignment**:
   - Ensure the six facts (a-f) are used exactly once across the three conditions.
   - Confirm the order of evaluation (Condition 1 → 2 → 3) is strictly followed.

## Cautions
- The exact mapping of conditions to promotions is inferred from retrieved examples and may vary slightly between instances.
- If multiple conditions are true, only the **first** in the sequence is applied.
- Avoid assuming conditions not explicitly tied to the current order's facts (e.g., membership status or weekend orders may not apply here).

Current observations and environment feedback always override this skill.