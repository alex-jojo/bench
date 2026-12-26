# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which promotion applies to an order by sequentially evaluating three predefined conditions using order metadata facts (a-f), with a default of "No promotion" if no conditions match.

## Possible Strategies
Evaluate three ordered conditions sequentially, applying the first true condition's associated promotion. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation framework ensures strict order compliance and default fallback.
- **OD-od12-h15**: Confirms that `c AND d` (App + subtotal ≥ CNY 200) maps to "Free shipping" in some cases.
- **OD-od12-h12**: Provides a potential condition order: 1. `a AND b` → "Double points", 2. `c AND d` → "CNY 20 off", 3. `e AND f` → "Free shipping".

## Execution Checklist
1. **Parse order metadata**:
   - `a` = `prior_completed_orders == 0` → **False** (2 orders)
   - `b` = `membership_status == "Member"` → **False** ("Regular customer")
   - `c` = `order_channel == "App"` → **True**
   - `d` = `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **True** (218)
   - `e` = `product_brands == "Includes a store-brand item"` → **True**
   - `f` = `order_day == "Saturday" OR "Sunday"` → **True** (Saturday)

2. **Evaluate conditions in order**:
   - **Condition 1**: `a AND b` → **False** (a = false)
   - **Condition 2**: `c AND d` → **True** (c = true, d = true) → Apply **"CNY 20 off"**
   - **Condition 3**: `e AND f` → **Not evaluated** (Condition 2 was true)

3. **Default fallback**: Not required as Condition 2 was true.

## Cautions
- Conditions must be evaluated in strict order; higher-priority conditions override lower ones.
- Membership status "Regular customer" explicitly negates condition `b`.
- Order day must be checked explicitly for weekend (Saturday/Sunday).
- Conflicting mappings between `c AND d` and `e AND f` in retrieved skills suggest condition order may vary by instance. Always follow the current task's condition order.

Current observations and environment feedback always override this skill.