

If a (prior_completed_orders=0) → Label 'Double points'.
If f (order_day='Saturday' OR 'Sunday') → Label 'Free shipping'.
If d (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → Label 'CNY 20 off'.
Else → Label 'No promotion'.

Default: 'No promotion' when all three conditions (a, f, d) are false. Membership status (b) and store-brand item (e) are not part of conditions but may affect default.
