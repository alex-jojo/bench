

Ordered decisions:
1. If merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 AND product_brands=Includes a store-brand item → "CNY 20 off"
2. Else if order_day=Saturday/Sunday → "Free shipping"
3. Else if prior_completed_orders==0 AND membership_status="Member" AND order_channel="App" → "Double points"
4. Else → "No promotion"

Dependencies: d (merchandise_subtotal_cny_before_discounts_excluding_shipping≥200), e (product_brands=Includes a store-brand item), f (order_day=Saturday/Sunday), a (prior_completed_orders=0), b (membership_status="Member"), c (order_channel="App")

State transitions: Check d&e first (highest priority), then f, then a&c&b. Default to No promotion if all false.

Selection: CNY 20 off (d&e), Free shipping (f), Double points (a&c&b), No promotion (default).
