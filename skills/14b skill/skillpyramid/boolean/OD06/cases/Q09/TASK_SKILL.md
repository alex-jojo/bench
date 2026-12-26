# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using available facts to determine the correct promotion label for a given order.

## Possible Strategies
1. Parse order facts into boolean variables (a-f)
2. Evaluate conditions in sequence based on retrieved skill patterns
3. Select first matching promotion from allowed labels
4. Apply default if no conditions match

## Retrieved Lessons
- From OD-od06-h15: Weekend orders (f=true) directly trigger "Free shipping" if evaluated first
- From OD-od06-h20: App channel (c=true) + store-brand item (e=true) combination triggers "Free shipping"
- From OD-od06-h16: Member status (b=true) + store-brand item (e=true) combination triggers "CNY 20 off"
- From OD-od06-h13: Subtotal ≥ CNY 200 (d=true) + store-brand item (e=true) triggers "CNY 20 off"

## Execution Checklist
1. Identify boolean values for a-f based on order data:
   - a: prior_completed_orders == 0 (true)
   - b: membership_status == "Member" (false)
   - c: order_channel == "App" (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e: product_brands == "Includes a store-brand item" (true)
   - f: order_day == "Saturday" or "Sunday" (true)

2. Evaluate conditions in sequence:
   - First condition: Check if f (weekend) is true → "Free shipping"
   - Second condition: Check if c AND e are true → "Free shipping"
   - Third condition: Check if d AND e are true → "CNY 20 off"

3. Select first matching promotion:
   - Since f is true, "Free shipping" applies immediately

4. Default: "No promotion" if all conditions fail

## Cautions
- Ensure all six facts are uniquely used across conditions
- Maintain condition evaluation order as per retrieved skills
- Validate label mapping consistency across different scenarios
- When b is false (Regular customer), "CNY 20 off" and "Double points" promotions are not applicable

Current observations and environment feedback always override this skill.