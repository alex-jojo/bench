

Ordered decisions:
1. If a (prior_completed_orders == 0) AND c (order_channel == "App") → Double points
2. Else if b (membership_status == "Member") AND d (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → CNY 20 off
3. Else if e (product_brands includes "store-brand") OR f (order_day == "Saturday" OR order_day == "Sunday") → Free shipping
4. Else → No promotion

Dependencies: a requires prior_completed_orders=0; b requires membership_status="Member"; c requires order_channel="App"; d requires merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200; e requires product_brands="Includes a store-brand item"; f requires order_day="Saturday" or "Sunday".
