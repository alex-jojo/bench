

## Promotion Selection Rules
1. Evaluate conditions in this order: (a) first order, (c) app channel, (d) subtotal ≥200, (e) store-brand item, (f) weekend day
2. Select the first true condition's corresponding promotion:
   - (a) → Double points
   - (c) → CNY 20 off
   - (d) → Free shipping
3. If all conditions false, default to 'No promotion'

## Condition Mapping
- (a) First order: prior_completed_orders == 0
- (c) App channel: order_channel == 'App'
- (d) Subtotal ≥200: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200
- (e) Store-brand item: product_brands contains 'store-brand'
- (f) Weekend day: order_day in ['Saturday', 'Sunday']
