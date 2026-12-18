

Ordered decisions:
1. If (a AND c) → "Double points"
2. Else if (f) → "Free shipping"
3. Else if (d AND e) → "CNY 20 off"
4. Else → "No promotion"

Dependencies:
a = prior_completed_orders == 0
b = membership_status == 'Member'
c = order_channel == 'App'
d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
e = product_brands == 'Includes a store-brand item'
f = order_day in ['Saturday', 'Sunday']

Operation: Evaluate conditions in sequence
Required inputs: a, b, c, d, e, f
Produced outputs: Promotion label
Acceptance: First true condition determines label; default if all false
