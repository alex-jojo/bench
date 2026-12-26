

Ordered decisions:
1. If (a = true) → label 'Double points'
2. Else if (c = true AND d = true) → label 'CNY 20 off'
3. Else if (e = true OR f = true) → label 'Free shipping'
4. Else → label 'No promotion'

Dependencies:
- Condition 1 uses fact a (first order)
- Condition 2 uses facts c (app) and d (subtotal ≥200)
- Condition 3 uses facts e (store-brand item) and f (weekend order)
