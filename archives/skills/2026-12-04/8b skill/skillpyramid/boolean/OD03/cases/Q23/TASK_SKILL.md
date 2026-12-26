# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a predefined ordered sequence of order attributes.

## Possible Strategies
1. Check if the order is a first-time purchase (a) 
2. Verify store-brand item inclusion (e) 
3. Confirm weekend order placement (f) 
4. Use "No promotion" as default if all conditions are false

## Retrieved Lessons
- When a customer has no prior orders (a = true) and other conditions are false, the promotion is "Double points" (OD-od03-h05)
- Condition order determines promotion selection (OD-od03-h20)
- Weekend orders (f) may not always trigger specific promotions (OD-od03-h17)
- Store-brand items (e) can influence promotions but are secondary to condition order (OD-od03-h13)

## Execution Checklist
1. Check if prior_completed_orders = 0 (condition a)
2. If a is true, select "Double points" as promotion
3. If a is false, check if product_brands includes store-brand item (condition e)
4. If e is true, consider "CNY 20 off" promotion
5. If e is false, check if order_day is Saturday/Sunday (condition f)
6. If f is true, consider "Free shipping" promotion
7. If all conditions are false, select "No promotion" as default

## Cautions
- Always evaluate conditions in the specified order (a → e → f)
- Verify condition-to-promotion mappings based on historical patterns
- Avoid assuming other conditions unless explicitly confirmed by observations
- The feedback semantics mean correct labels confirm selections while incorrect feedback only rules out submitted options

Current observations and environment feedback always override this skill.