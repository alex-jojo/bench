---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in strict sequence: a → b → c → d → e → f. Even if an earlier condition appears true, check all in order.
2. Parse each condition as a single fact or combined facts (AND/OR) from the order's six unique facts.
3. Map facts to promotions: a → No promotion, b → Double points, c → Free shipping, d → CNY 20 off, e → Double points, f → Free shipping.
4. If feedback indicates an incorrect label, re-examine conditions and facts.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Verify the order_channel field exactly as recorded (e.g., 'Website' vs 'App')
2. Check the merchandise subtotal against the 200 CNY threshold for condition d
3. Evaluate conditions in sequence: a → b → c → d → e → f
4. Apply first true condition's promotion; default if all false
5. Check order day (f) first for weekend promotions
6. Check membership status (b) first to determine eligibility for member-specific promotions (Double points)

condition-syntax.md## References
Consult a linked note when its description applies to the order.

[-] condition-syntax.md: Examples of parsing condition syntax from the task definition.
