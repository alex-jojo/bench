# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on sequential condition checks, prioritizing new customers and store-brand items.

## Possible Strategies
1. Check if the customer is a new customer (a = true). If true, apply "Double points".
2. If not, check if the order includes a store-brand item (e = true) and was placed on a weekend (f = true). If true, apply "Free shipping".
3. If neither, check if the subtotal meets the threshold (d = true) and the order was placed through the app (c = true). If true, apply "CNY 20 off".
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h10**: New customers (a = true) trigger "Double points" as the first priority.
- **OD-od12-h20**: Store-brand items (e = true) combined with weekend orders (f = true) trigger "Free shipping".
- **OD-od12-h13**: Members (b = true) on weekends (f = true) trigger "CNY 20 off", but this is overridden by higher-priority conditions.

## Execution Checklist
1. **Check new customer status (a)**:  
   - If `prior_completed_orders == 0`, proceed to apply "Double points".
2. **Check store-brand and weekend (e AND f)**:  
   - If `product_brands includes store-brand` **and** `order_day is Saturday/Sunday`, apply "Free shipping".
3. **Check subtotal and app (d AND c)**:  
   - If `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` **and** `order_channel is app`, apply "CNY 20 off".
4. **Default**: If all conditions fail, select "No promotion".

## Cautions
- Conditions must be evaluated in the strict order: **a → e AND f → d AND c**.
- "No promotion" is only valid if all conditions fail.
- Ensure accurate extraction of facts like `product_brands`, `order_day`, and `order_channel` from the order data.

Current observations and environment feedback always override this skill.