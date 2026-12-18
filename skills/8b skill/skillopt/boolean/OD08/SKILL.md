

Ordered decisions: Evaluate conditions in sequence. First true condition determines promotion. If none true, use default 'No promotion'.

Condition 1: (order_channel == 'App' OR merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → 'CNY 20 off'
Condition 2: (product_brands includes 'store-brand' OR order_day is Saturday/Sunday) → 'Free shipping'
Condition 3: (prior_completed_orders == 0 OR membership_status == 'Member') → 'Double points'

Exception: If (membership_status == 'Member' AND order_day is Saturday/Sunday), prioritize 'CNY 20 off' over Condition 1.
