# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on sequential condition evaluation, applying the first true condition's promotion. If all conditions are false, apply the default promotion.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - First, check if the customer has no prior orders (a) and is a member (b) for "CNY 20 off".
   - If not, check if the subtotal meets the CNY 200 threshold (d) and includes a store-brand item (e) for "Free shipping".
   - If not, check if the order was placed on a weekend (f) for "Double points".
   - If all conditions fail, apply "No promotion".

## Retrieved Lessons
- Use membership and first-order status for "CNY 20 off" (od-od10-h03).
- Apply "CNY 20 off" for subtotal ≥ CNY 200 (od-od10-h16).
- Prioritize first-order app users for "Double points" (od-od10-h13).
- Use ordered condition evaluation with fallback (od-od10-h17).

## Execution Checklist
- **Check if the customer has no prior orders (a) and is a member (b)**: 
  - If true, apply "CNY 20 off".
- **If not, check if the subtotal meets CNY 200 (d) and includes a store-brand item (e)**: 
  - If true, apply "Free shipping".
- **If not, check if the order was placed on a weekend (f)**: 
  - If true, apply "Double points".
- **If all conditions fail**, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order.
- Default applies only if all three conditions are false.
- Ensure the promotion mappings align with the conditions.