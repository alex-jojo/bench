# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the first applicable promotion from a predefined hierarchy by evaluating customer order facts (a-f) in a prioritized sequence, with fallback to "No promotion" if no conditions match.

## Possible Strategies
Evaluate three ordered conditions (each combining facts a-f) in sequence, applying the first true condition's mapped promotion. If none match, apply the default "No promotion".

## Retrieved Lessons
- **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence as defined by the store's rules, with the first true condition taking precedence.
- **OD-od05-h17**: When fact d (subtotal ≥ CNY 200) is true, it may trigger "Free shipping" if it is the first condition evaluated.
- **OD-od05-h13**: When fact d is true and other conditions (e.g., b, c) are also true, "CNY 20 off" may apply if d is the first condition evaluated.
- **OD-od05-h09**: Provisional rule suggests Condition 1 could be (a AND b) → "Double points", Condition 2 (c AND d) → "CNY 20 off", Condition 3 (e OR f) → "Free shipping".

## Execution Checklist
1. **Parse order metadata** into the six facts (a-f):
   - a: First order (prior_completed_orders = 0) → True
   - b: Membership status is "Member" → True
   - c: Order placed through the app (order_channel = "App") → True
   - d: Merchandise subtotal ≥ CNY 200 → True (218 CNY)
   - e: Order includes a store-brand item → False (third-party brands)
   - f: Order placed on Saturday/Sunday → False (Wednesday)

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely (a AND b) → "Double points" (from OD-od05-h09). Both a and b are true → **Condition 1 is true**.
   - If Condition 1 is false, evaluate **Condition 2**: Likely (c AND d) → "CNY 20 off" (from OD-od05-h13). Both c and d are true → **Condition 2 is true**.
   - If Condition 2 is false, evaluate **Condition 3**: Likely (e OR f) → "Free shipping" (from OD-od05-h17). e and f are false → **Condition 3 is false**.

3. **Apply the first true condition**:
   - Since Condition 1 is true, apply **"Double points"**.

4. **Default to "No promotion"** if all conditions are false.

## Cautions
- The exact order of conditions is critical. If the conditions were ordered differently (e.g., d first), the result could change.
- Ensure that all six facts are uniquely used across the three conditions (no overlaps).
- The mapping of conditions to promotions (e.g., Condition 1 → "Double points") is inferred from retrieved skills but may vary by store rules.
- Historical feedback (e.g., OD-od05-h17) shows that d can trigger different promotions depending on condition order, but in this case, Condition 1 takes precedence.

Current observations and environment feedback always override this skill.