---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate the three conditions in **strict sequence**. Apply the **first true condition** (regardless of other conditions). If none are true, apply the default promotion. Use the following explicit mappings:

### Condition-to-Promotion Mapping Table
| Condition | Promotion       | Trigger Logic                                      |
|----------|------------------|-----------------------------------------------------|
| Condition 1: `a AND (d OR e)` | Free shipping    | First order (a) + (subtotal ≥ CNY200 (d) OR store-brand item (e)) |
| Condition 2: `c AND d`        | Free shipping    | App placement (c) AND subtotal ≥ CNY200 (d)        |
| Condition 3: `b AND a`        | Double points    | Member (b) AND first order (a)                     |
| Default   | No promotion     | None of the above conditions are true              |

## Store Evidence
- If a store-brand item (e) is present, **do not default to 'No promotion'**—always check if it satisfies Condition 1 or 3.
- If multiple conditions could apply (e.g., both Condition 1 and 3 are true), **apply the first condition in the table** (Condition 1 takes precedence over Condition 3).
- The presence of `f` (weekend order) has no impact unless explicitly included in a condition.

## References
- For orders with `a` (first order) and `e` (store-brand item), prioritize 'Free shipping' over 'Double points' due to Condition 1's precedence.