# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence, with a default of "No promotion" if none apply.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. Check if the order has membership (b) and was placed via app (c). If both true, apply "Free shipping".
3. Check if the subtotal meets the threshold (d) and includes a store-brand item (e). If both true, apply "Double points".
4. If none of the above conditions are true, apply "No promotion".

## Retrieved Lessons
- **condition-based-promotion-assignment**: Evaluates conditions in sequence to apply the first valid promotion.
- **OD-od02-h10**: Applies "CNY 20 off" when the subtotal meets the threshold (d).
- **OD-od02-h17**: Applies "Double points" when the order includes a store-brand item (e).

## Execution Checklist
1. **Check if the order is a first order (a)**:
   - Fact: `prior_completed_orders` = 2 → **False**.
2. **Check if the order has membership (b) and was placed via app (c)**:
   - Membership: `Member` → **True**.
   - App: `Website` → **False**.
   - Condition (b AND c): **False**.
3. **Check if the subtotal meets the threshold (d) and includes a store-brand item (e)**:
   - Subtotal: 218 CNY → **True**.
   - Store-brand item: `Third-party brands only` → **False**.
   - Condition (d AND e): **False**.
4. **Apply default promotion**:
   - All conditions are false → **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order (a → b/c → d/e).
- Verify that each of the six facts is used exactly once across the three conditions.
- If the order includes a store-brand item (e) and was placed on a weekend (f), "Double points" may apply, but this is not part of the three conditions in this framework.