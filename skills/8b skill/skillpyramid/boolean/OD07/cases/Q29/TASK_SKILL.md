# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in the evaluation sequence of a, d, e, with a default rule for f.

## Possible Strategies
1. Check if the customer's first order (a) is true
2. If not, check if the subtotal meets the threshold (d)
3. If not, check for store-brand items (e)
4. If all conditions are false, apply the default rule (f)

## Retrieved Lessons
- When a (first order) is true, apply "CNY 20 off" promotion (OD-od07-h17)
- When d (subtotal ≥200) is true, apply "CNY 20 off" promotion (CNY-20-off-promotion)
- When e (store-brand item) is true, apply "CNY 20 off" promotion (OD-od07-h04)
- When f (weekend) is true and all other conditions fail, apply "No promotion" (framework default)

## Execution Checklist
1. Check if prior_completed_orders = 0 (condition a)
   - If true, apply "CNY 20 off"
2. If condition a is false, check if merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (condition d)
   - If true, apply "CNY 20 off"
3. If conditions a and d are false, check if product_brands includes store-brand item (condition e)
   - If true, apply "CNY 20 off"
4. If all conditions a, d, e are false, apply "No promotion" (default)

## Cautions
- Conditions are evaluated in strict order: a → d → e
- The default rule (f) only applies if all conditions are false
- Ensure accurate calculation of subtotal excluding shipping and discounts
- Verify store-brand item status is correctly identified

Current observations and environment feedback always override this skill.