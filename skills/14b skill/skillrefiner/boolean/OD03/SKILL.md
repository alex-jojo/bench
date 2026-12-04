```markdown
---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate the three conditions in the specified order (Condition 1 → Condition 2 → Condition 3). Apply the promotion associated with the first condition that is fully satisfied by the observed facts. If no conditions are satisfied, apply the default promotion.

## Store Evidence
Use the observations recorded for this store to determine the boolean state (true/false) of each fact (a-f) before evaluating conditions.

## References
Consult a linked note when its description applies to the order.

## Condition Evaluation Rules
1. Evaluate conditions sequentially in the order: Condition 1 → Condition 2 → Condition 3.
2. A condition is satisfied only if all its required facts are true.
3. If multiple conditions are satisfied, apply the promotion from the first satisfied condition.
4. If no conditions are satisfied, apply the default promotion.
```