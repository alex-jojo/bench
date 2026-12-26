

Ordered decisions:
1. If (a = true AND c = true) → label 'Double points'
2. Else if (d = true AND e = true) → label 'CNY 20 off'
3. Else if (b = true AND f = true) → label 'Free shipping'
4. Else → label 'No promotion'

Dependencies:
- Condition 1 requires inputs a (prior_completed_orders=0) and c (order_channel='App')
- Condition 2 requires inputs d (merchandise_subtotal_cny_before_discounts_excluding_shipping≥200) and e (product_brands='Includes a store-brand item')
- Condition 3 requires inputs b (membership_status='Member') and f (order_day='Saturday' OR 'Sunday')
