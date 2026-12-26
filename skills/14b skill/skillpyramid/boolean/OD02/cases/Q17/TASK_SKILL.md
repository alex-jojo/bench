# Promotion Evaluation Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (e.g., "Double points", "Free shipping") by evaluating three ordered conditions using binary facts about the order.

## Possible Strategies
Evaluate three predefined conditions in sequence using the provided facts. Apply the first condition that evaluates to true. If none are true, apply the default "No promotion".

## Retrieved Lessons
- **ordered-condition-promotion-evaluation**: Conditions must be evaluated in a predefined order. The first true condition determines the promotion. Default is used only if all conditions are false.
- **OD-od02-h07**: When `a AND d` (first order + subtotal ≥ 200) is true, "CNY 20 off" applies. However, this condition is not met here since `a` is false.
- **OD-od02-h09**: When `c AND d` (app + subtotal ≥ 200) is true, "Double points" applies. This is the case here.

## Execution Checklist
1. Parse order facts into boolean variables:
   - a: `prior_completed_orders == 0` → **False** (2 prior orders)
   - b: `membership_status == "Member"` → **True**
   - c: `order_channel == "App"` → **True**
   - d: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → **True** (218 CNY)
   - e: `product_brands == "Includes a store-brand item"` → **True**
   - f: `order_day == "Saturday"` → **True**

2. Evaluate conditions in order:
   - **Condition 1**: `c AND d` → **True** (App + subtotal ≥ 200) → Apply "Double points"
   - **Condition 2**: `e AND f` → **True** (store-brand + weekend), but not evaluated since Condition 1 was true
   - **Condition 3**: `a AND b` → **False** (not first order)

3. If all conditions were false, apply "No promotion".

## Cautions
- Conditions must be evaluated in the exact predefined order. Changing the order may lead to incorrect promotions.
- The default "No promotion" is only used when all three conditions are explicitly false.
- Ensure all six facts are used exactly once across the three conditions. Overlapping or missing facts may invalidate the logic.

Current observations and environment feedback always override this skill.