---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Conditions and Promotions
Evaluate the following ordered conditions in sequence. The first true condition determines the promotion. If none apply, use the default.

### Condition 1: (b AND e) → 'Double points'
- Membership status is 'Member' (b) AND order includes a store-brand item (e)

### Condition 2: (d AND f) → 'CNY 20 off'
- Merchandise subtotal ≥200 (d) AND order placed on Saturday/Sunday (f)

### Condition 3: (a AND c) → 'Free shipping'
- First order (a) AND placed through the app (c)

### Default: 'No promotion'
- If none of the above conditions are met

## Key Observations
- Trace OD04/H04 confirms 'Double points' applies when b (Member) and e (store-brand item) are true.
- Trace OD04/H20 confirms 'Free shipping' applies when e (store-brand item) and f (weekend order) are true.
- Trace OD04/H05 confirms the default applies when all three conditions are false (c, d, e, f true but a, b false).
- Trace OD04/H15 shows (a AND c AND d) triggers 'Double points', suggesting e may not be required for this promotion in some cases.
- Trace OD04/H02 confirms 'CNY 20 off' applies when d (subtotal ≥200) is true even without f (weekend), indicating potential condition overlap.
