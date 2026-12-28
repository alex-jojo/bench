

Ordered decisions: f=True → 'Free shipping'; a=True → 'No promotion'; d=True → 'CNY 20 off'; default → 'No promotion'

If a is true, then promotion is 'No promotion'.

Dependencies: f requires order_day='Saturday' or 'Sunday'; a requires prior_completed_orders=0; d requires merchandise_subtotal_cny_before_discounts_excluding_shipping>=200
