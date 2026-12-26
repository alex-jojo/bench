

Ordered decisions:
1. If (a AND b) → 'Double points'
2. Else if (c AND d) → 'CNY 20 off'
3. Else if (e OR f) → 'Free shipping'
4. Else → 'No promotion'

Dependencies:
- Condition 1: a (first order), b (Member status)
- Condition 2: c (App), d (subtotal ≥200)
- Condition 3: e (store-brand item) OR f (weekend)
- Default: All facts false

Fact usage:
- a: Condition 1
- b: Condition 1
- c: Condition 2
- d: Condition 2
- e: Condition 3
- f: Condition 3

Label mappings:
- 'Double points': (a AND b)
- 'CNY 20 off': (c AND d)
- 'Free shipping': (e OR f)
- 'No promotion': Default
