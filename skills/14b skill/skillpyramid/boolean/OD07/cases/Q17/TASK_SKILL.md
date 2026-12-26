# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Evaluate condition 1 (a: first order) using the six facts.
2. If condition 1 is not met, evaluate condition 2 (b and c: member + app).
3. If condition 2 is not met, evaluate condition 3 (d, e, and f: subtotal ≥200, store-brand item, weekend).
4. If all conditions fail, apply the default promotion ("No promotion").

## Retrieved Lessons
- **promotion-determination-abstract-pattern**: Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.
- **promotion-determination-condition-ordering**: Determine the applicable promotion by evaluating three ordered conditions based on six facts (a-f), applying the first matching condition.
- **OD-od07-h03**: For orders with `prior_completed_orders = 0` (a), `membership_status = "Member"` (b), and `product_brands = "Includes a store-brand item"` (e), but **order_channel = "Website"** (¬c) and **merchandise_subtotal_cny_before_discounts_excluding_shipping < 200** (¬d), the promotion **"Double points"** is **not applicable**.
- **OD-od07-h08**: For orders placed on weekends (Saturday/Sunday) with a merchandise subtotal ≥ CNY 200 (`f AND d`), apply **"CNY 20 off"**.
- **OD-od07-h13**: If the customer is a **Member** (b) **and** the order was placed on a **Saturday/Sunday** (f), then a promotion applies (e.g., "Double points").

## Execution Checklist
1. **Check condition 1**: Is `prior_completed_orders = 0` (a)? If true, apply the promotion associated with this condition.
2. **Check condition 2**: Are `membership_status = "Member"` (b) and `order_channel = "App"` (c) both true? If true, apply the promotion associated with this condition.
3. **Check condition 3**: Are `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` (d), `product_brands = "Includes a store-brand item"` (e), and `order_day = "Saturday"` or `"Sunday"` (f) all true? If true, apply the promotion associated with this condition.
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- Avoid assuming condition order; evaluate conditions in the specified sequence.
- Validate fact truth values against observations.
- The exact mapping of conditions to promotions may vary, and this skill assumes the first true condition determines the promotion label.

Current observations and environment feedback always override this skill.