---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
Ordered conditions:
1. (a AND f) → 'Free shipping'
2. (b AND d) → 'CNY 20 off'
3. (c AND e) → 'CNY 20 off'
Default: 'No promotion'

## Key Observations
- OD05/H05: (a AND f) triggers 'Free shipping' (supported by correct label)
- OD05/H03: (b AND d) triggers 'CNY 20 off' (supported by correct label)
- OD05/H13: (b AND d) overrides (a AND f) despite both being true (conflict noted)
- OD05/H01: (a AND d AND e) does not trigger 'Free shipping' (invalidates f-only condition)
- OD05/H18: (d AND e) triggers 'CNY 20 off' (supported by correct label)
- OD05/H07: Default applies when all conditions false (supported by correct label)

## Conflicts
- H13 contradicts H05 by showing (a AND f) should not override (b AND d) if both are true
- H01 invalidates weekend-only triggers for 'Free shipping'
