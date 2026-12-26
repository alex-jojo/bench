# Promotion Determination Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order attributes and condition prioritization.

## Possible Strategies
1. Evaluate conditions in order of priority: first order (a), then member/app (b/c), then store-brand/subtotal (e/d).
2. Apply the first true condition. If none are true, default to "No promotion".

## Retrieved Lessons
- **OD-od03-h16**: "Double points" applies when a (first order), c (app), and e (store-brand item) are true.
- **OD-od03-h15**: "Free shipping" applies when e (store-brand) and d (subtotal ≥ 200) are true.
- **OD-od03-h12**: "CNY 20 off" applies when b (member) and c (app) are true.

## Execution Checklist
1. **Check first order (a)**: Is `prior_completed_orders` 0?  
   - Yes → Apply "Double points" (via OD-od03-h16).  
   - No → Proceed to next condition.  
2. **Check member/app (b and c)**: Is `membership_status` "Member" and `order_channel` "App"?  
   - Yes → Apply "CNY 20 off" (via OD-od03-h12).  
   - No → Proceed to next condition.  
3. **Check store-brand/subtotal (e and d)**: Does `product_brands` include "store-brand" and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200?  
   - Yes → Apply "Free shipping" (via OD-od03-h15).  
   - No → Default to "No promotion".  

## Cautions
- Ensure each fact (a-f) is used exactly once across conditions.  
- Prioritize condition checks in the order: a → (b/c) → (e/d).  
- If multiple conditions are true, apply the first one in the sequence.  
- Environment feedback always overrides the skill's recommendations.