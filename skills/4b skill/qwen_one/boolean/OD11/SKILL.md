

The promotion applied by the store is determined by the following conditions:

1. **If the merchandise subtotal is at least CNY 200 and the order includes a store-brand item**, then **CNY 20 off** is applied.  
2. **If the order is placed on Saturday or Sunday**, then **Free shipping** is applied.  
3. **If the customer is a first-time order placed through the app**, then **Double points** is applied.  
4. **Default**: **No promotion**.

### Key Observations:
- **CNY 20 off** is triggered when both the subtotal meets the threshold (≥ CNY 200) and the order includes a store-brand item (e.g., H05, H17, H18).
- **Free shipping** is applied when the order is placed on a weekend (Saturday/Sunday), but this is overridden if other conditions are met.
- **Double points** are applied for first-time orders placed via the app (a and c), but this is only valid if no higher-priority conditions are met.
- **No promotion** is the default when none of the above conditions apply (e.g., H03, H10, H12).

### Example:
For an order with a subtotal of CNY 218, a store-brand item, and placed on Saturday, **CNY 20 off** is applied because the first condition (d and e) is met. If the order is placed on a weekday, the default **No promotion** is applied unless other conditions are triggered.

### Skill for Future Cases:
```markdown
If (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 and product_brands == "Includes a store-brand item") → "CNY 20 off"
Else if (order_day == "Saturday" or order_day == "Sunday") → "Free shipping"
Else if (prior_completed_orders == 0 and order_channel == "App") → "Double points"
Else → "No promotion"
```