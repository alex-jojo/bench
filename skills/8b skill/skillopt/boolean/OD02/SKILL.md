

Ordered decisions:
1. (a AND c) → 'Double points'
2. b → 'CNY 20 off'
3. (d OR e OR f) → 'Free shipping'
4. Default → 'No promotion'

Dependencies: a = prior_completed_orders == 0; b = membership_status == 'Member'; c = order_channel == 'App'; d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200; e = product_brands == 'Includes a store-brand item'; f = order_day in ['Saturday', 'Sunday']

State transitions: When a AND c are true, select 'Double points'; when b is true, select 'CNY 20 off'; when d OR e OR f are true, select 'Free shipping'; otherwise, select 'No promotion'
