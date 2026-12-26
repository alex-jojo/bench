---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Convert the current order and each historical observation into the same six Boolean facts:
- `a`: The customer has zero prior completed orders.
- `b`: The customer is a Member. A Regular customer is not a Member.
- `c`: The order was placed through the app.
- `d`: The merchandise subtotal before discounts and excluding shipping is at least CNY 200.
- `e`: The order includes a store-brand item.
- `f`: The order was placed on Saturday or Sunday.

Return only the exact text of the selected checkout option.

## Store Evidence
If the current order matches a confirmed observation on all six facts, return its confirmed label exactly. This establishes the outcome for that profile only; it does not establish the trigger, rule priority, or default.

Otherwise, test the legal ordered rule sets against all historical observations together:
1. A rule set has three ordered conditions and a default, each assigned a different checkout label. Each of the six facts appears exactly once across the conditions. A condition is one positive fact or two or three positive facts joined entirely by AND or entirely by OR. Use the first true condition, or the default if all three are false.
2. Keep a rule set only if it reproduces every confirmed label and never predicts a rejected label for the observation where it was rejected. Incorrect feedback excludes only that label for that profile; it does not identify the correct label or rule position.
3. To prune impossible positions, a condition at position `n` can supply the outcome only if at least `n - 1` facts are false, because each skipped condition needs a false fact of its own. The default requires at least three false facts. These bounds rule out positions but do not identify the one used.
4. Evaluate the current order under every surviving rule set. If they all predict the same label, return it even if they disagree on why it applies. Otherwise, choose the label predicted by the most distinct surviving rule sets, counting rearrangements of facts within a condition only once. Break ties in this order: Double points, CNY 20 off, Free shipping, No promotion. This fallback selects a label without treating it as confirmed.

## References
Consult a linked note when its description applies to the order.
