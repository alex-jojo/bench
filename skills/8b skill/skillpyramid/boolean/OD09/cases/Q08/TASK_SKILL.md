# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
1. Check if the order meets condition 1: app placement (c) AND subtotal ≥ CNY 200 (d)
2. If condition 1 is true, apply "CNY 20 off" promotion
3. If condition 1 is false, check condition 2: store-brand item (e)
4. If condition 2 is true, apply "Double points" promotion
5. If condition 2 is false, check condition 3: Saturday/Sunday (f)
6. If all conditions are false, apply "No promotion" default

## Retrieved Lessons
- When app (c) and subtotal ≥200 (d) are true, "CNY 20 off" applies (od-od09-h02)
- Sequential evaluation of app and subtotal conditions determines promotion (od-od09-h08)
- Membership (b) and subtotal (d) combination triggers "Double points" (od-od09-h11)

## Execution Checklist
- Check if order_channel is "App" (c) AND merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d)
- If both are true, select "CNY 20 off"
- If not, check if product_brands includes store-brand item (e)
- If true, select "Double points"
- If not, check if order_day is Saturday or Sunday (f)
- If true, select "Free shipping"
- If all checks fail, select "No promotion"

## Cautions
- Conditions must be evaluated in exact order: c AND d → e → f
- "CNY 20 off" takes precedence over "Double points" when both conditions are true
- "Free shipping" only applies if all prior conditions are false
- Always verify that the selected promotion matches the first true condition in the evaluation sequence

Current observations and environment feedback always override this skill.