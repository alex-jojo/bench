# Determine Promotion Based on Order Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's facts and condition evaluation rules.

## Possible Strategies
Evaluate the order's facts in sequence to determine the first applicable promotion condition. The conditions are checked in order, and the first true condition determines the promotion. If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h17**: A first-order member (a AND b) qualifies for "Double points".
- **OD-od12-h01**: The first condition is a AND b, leading to "Double points".
- **OD-od12-h07**: Membership (b) alone triggers "CNY 20 off", but this is overridden by a AND b in this case.

## Execution Checklist
1. **Check if the customer is a first-order (a)**: True (prior_completed_orders = 0).
2. **Check if the customer is a member (b)**: True (membership_status = "Member").
3. **Check if a AND b is true**: True → Apply "Double points".
4. **If a AND b is false, check c AND d (app + subtotal ≥200)**: True (c and d are true), but this is not the first true condition.
5. **If c AND d is false, check e OR f (store-brand + weekend)**: e is true but f is false → false.
6. **Default to "No promotion" if none apply**.

## Cautions
- Ensure conditions are evaluated in order. Conflicting facts may require re-evaluation of condition logic.
- The first true condition takes precedence over subsequent ones.
- Verify that the correct promotion label matches the first true condition's mapping.