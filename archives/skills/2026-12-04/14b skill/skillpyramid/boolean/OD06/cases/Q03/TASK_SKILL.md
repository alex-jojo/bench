# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on ordered condition evaluation

## Possible Strategies
Evaluate conditions in priority order using the shared framework:
1. Check if merchandise subtotal ≥ CNY 200 AND includes store-brand item (d AND e)
2. Check if Member status AND subtotal ≥ 200 AND includes store-brand item (b AND d AND e)
3. Check if first order AND subtotal ≥ 200 AND includes store-brand item (a AND d AND e)
Default to "No promotion" if all conditions fail

## Retrieved Lessons
- OD-od06-h12: Free shipping applies when d (subtotal ≥ 200) AND e (store-brand item) are true
- free-shipping-for-app-store-brand: App placement (c) AND store-brand item (e) is a lower-priority condition
- od-od06-h16: Weekend placement (f) AND store-brand item (e) is not applicable here (order on Wednesday)

## Execution Checklist
1. Verify d (merchandise subtotal ≥ CNY 200) is true (218 ≥ 200)
2. Verify e (includes store-brand item) is true
3. Apply first true condition:
   - If d AND e are true → "Free shipping"
   - If b (Member) AND d AND e are true → "CNY 20 off"
   - If a (first order) AND d AND e are true → "Double points"
4. Default to "No promotion" if all conditions fail

## Cautions
- Order was placed on Wednesday (f = false), so weekend-based conditions are excluded
- Membership status is "Regular customer" (b = false), so Member-based conditions are excluded
- Prior orders count is zero (a = true) but does not override higher-priority conditions

Current observations and environment feedback always override this skill.