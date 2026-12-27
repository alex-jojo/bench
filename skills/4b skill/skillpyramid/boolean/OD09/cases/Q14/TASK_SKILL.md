# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order-specific conditions in sequence, prioritizing first-order app users and store-brand items.

## Possible Strategies
Evaluate conditions in order of precedence: first-order app users (a & c), then store-brand subtotal (d & e), then weekend placement (f), defaulting to no promotion if none apply.

## Retrieved Lessons
- **OD-od09-h10**: Apply "Double points" when a (first-order) and c (app) are true.
- **OD-od09-h16**: Apply "CNY 20 off" when d (subtotal ≥ 200) and e (store-brand item) are true, after checking higher-priority conditions.
- **OD-od09-h13**: Apply "CNY 20 off" when e (store-brand item) and f (weekend) are true, but only if not overridden by higher-priority conditions.
- **double-points-first-order-app**: Apply "Double points" when a (first-order) and c (app) are true.

## Execution Checklist
1. **Check if a (first-order) and c (app) are both true**:
   - `a`: prior_completed_orders = 0 (true)
   - `c`: order_channel = "App" (true)
   - **Apply "Double points"**.
2. If not, **check if d (subtotal ≥ 200) and e (store-brand item) are both true**:
   - `d`: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 (true)
   - `e`: product_brands = "Includes a store-brand item" (true)
   - **Apply "CNY 20 off"**.
3. If not, **check if f (weekend) is true**:
   - `f`: order_day = "Wednesday" (false)
   - **Do not apply "Free shipping"**.
4. If none apply, **default to "No promotion"**.

## Cautions
- Ensure conditions are evaluated in strict order; overlapping facts (e.g., store-brand) may trigger multiple conditions but only the first true one applies.
- The order day (Wednesday) is not a weekend, so "Free shipping" is not applicable.
- The first true condition in the evaluation sequence (a & c) takes precedence over subsequent conditions.