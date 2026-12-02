

Always evaluate conditions in this order: 1) order_day (Saturday/Sunday), 2) merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200, 3) (order_channel is App AND product_brands includes store-brand item)

Verify that 'order_day' is explicitly checked before checking subtotal thresholds

Evaluate conditions in this order: a (first order), c (app channel), f (Saturday/Sunday)

Condition a (first order) → 'Double points' promotion
