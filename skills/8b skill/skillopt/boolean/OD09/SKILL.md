

Ordered decisions:
1. If (b AND f) is true, label is 'CNY 20 off'.
2. Else if (a AND d) is true, label is 'Double points'.
3. Else if (c AND e) is true, label is 'Free shipping'.
4. Else → label 'No promotion'.

Dependencies:
- Condition 1: b (membership) AND f (Saturday/Sunday)
- Condition 2: a (first order) AND d (subtotal ≥200)
- Condition 3: c (app) AND e (store-brand item)
- Default: No promotion if all conditions false

Ordered decisions:
1. If (e OR f) is true, label is 'Free shipping'.
2. Else if (c AND d) is true, label is 'CNY 20 off'.
3. Else if (a OR b) is true, label is 'Double points'.
4. Else → label 'No promotion'.

Dependencies:
- Condition 1: e (store-brand item) OR f (Saturday/Sunday)
- Condition 2: c (app) AND d (subtotal ≥200)
- Condition 3: a (first order) OR b (membership)
- Default: No promotion if all conditions false
