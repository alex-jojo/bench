# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the store's promotion based on order conditions evaluated in sequence.

## Possible Strategies
Evaluate the three conditions in order: first check if the order is a first order (a), then check if the subtotal meets the threshold (d), then check the order day (f). Apply the first true condition. If none are true, use the default.

## Retrieved Lessons
- If the order meets both d (subtotal ≥ CNY 200) and f (Saturday), apply "Free shipping".
- If the subtotal meets d, apply "CNY 20 off".
- If the order is placed on Saturday (f), apply "Free shipping".

## Execution Checklist
1. Check if the order is a first order (a): `prior_completed_orders == 0`  
   - If true, apply "Double points".
2. Check if the subtotal meets the threshold (d): `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200`  
   - If true, apply "CNY 20 off".
3. Check if the order was placed on Saturday (f): `order_day == "Saturday"`  
   - If true, apply "Free shipping".
4. If none of the above conditions are true, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify subtotal and day values against thresholds.  
- The order day (f) takes precedence over other conditions if both d and f are true.  
- The default ("No promotion") is only used if all three conditions are false.  
Current observations and environment feedback always override this skill.