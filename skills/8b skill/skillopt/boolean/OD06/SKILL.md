

Ordered decisions: 
1. If (order_day is Saturday or Sunday) → 'Double points'
2. Else if (order includes store-brand item) → 'Free shipping'
3. Else if (merchandise subtotal ≥ CNY 200) → 'CNY 20 off'
4. Else → 'No promotion'

Dependencies: 
- a (first order) → 'Double points'
- d (subtotal ≥ CNY 200) → 'CNY 20 off'
- e (store-brand) → 'Free shipping'
