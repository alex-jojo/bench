

Ordered decisions:
- If d is true → "Free shipping"
- If c is true and e is true → "Free shipping"
- If a is true → "Double points"
- Else → "No promotion"

Dependencies:
- 'd' requires merchandise_subtotal_cny_before_discounts_excluding_shipping>=200
- 'c' requires order_channel='App'
- 'e' requires order_include_store_brand_item=true
- 'a' requires prior_completed_orders=0

State transitions:
- d: subtotal>=200 → "Free shipping"
- c&e: app and store_brand → "Free shipping"
- a: first order → "Double points"
- Else: "No promotion"
