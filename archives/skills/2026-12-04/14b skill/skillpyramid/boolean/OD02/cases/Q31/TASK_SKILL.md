# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on ordered rule conditions for a given order

## Possible Strategies
Evaluate conditions in priority order: 
1. Check if order was placed via app (c) AND includes store-brand item (e)
2. Check if first order (a) AND subtotal ≥ CNY 200 (d)
3. Check if member (b) AND weekend order (f)
Apply first matching condition, default to "No promotion" if all fail

## Retrieved Lessons
- od-od02-h17: Store-brand item + app order triggers free shipping
- od-od02-h10: First order + subtotal ≥200 triggers CNY20 off
- od-od02-h08: Subtotal check reused across multiple promotions

## Execution Checklist
1. Check if (order_channel = "App" AND product_brands = "Includes a store-brand item") 
   - If true: Apply "Free shipping"
2. Else check if (prior_completed_orders = 0 AND merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
   - If true: Apply "CNY 20 off"
3. Else check if (membership_status = "Member" AND order_day is weekend)
   - If true: Apply "Double points"
4. If all above false: Apply "No promotion"

## Cautions
- Must evaluate conditions in strict sequence
- Subtotal threshold (CNY200) is critical for some promotions
- Membership status affects multiple conditions
- Order channel (app vs website) determines promotion eligibility

Current observations and environment feedback always override this skill.