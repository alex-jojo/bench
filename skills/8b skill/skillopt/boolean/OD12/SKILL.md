

Ordered decisions:
1. If a (prior orders 0) → 'Double points'
2. Else if (d OR f) [merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 OR order_day is Saturday/Sunday] → 'CNY 20 off'
3. Else if (b AND c) [membership_status == 'Member' AND order_channel == 'App'] → 'Double points'
4. Else if (c OR e) [order_channel == 'App' OR product_brands includes 'store-brand'] → 'Free shipping'
Default: 'No promotion'
