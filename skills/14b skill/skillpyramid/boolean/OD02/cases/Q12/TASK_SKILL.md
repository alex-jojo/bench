# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from four options based on ordered rule conditions using available order facts

## Possible Strategies
Evaluate three ordered conditions using available facts, applying the first true condition; default to no promotion if all conditions fail

## Retrieved Lessons
- od-od02-h10: First-order customers with subtotal ≥ CNY 200 qualify for "CNY 20 off" promotion
- od-od02-h02: Member app orders with store-brand items qualify for "Free shipping"
- check-subtotal-for-cny20-off: Shared validation for CNY 200 subtotal threshold

## Execution Checklist
1. Check if this is the customer's first order (prior_completed_orders = 0) AND merchandise subtotal ≥ CNY 200
   - If true, apply "CNY 20 off" promotion
2. Check if membership status is "Member" AND order placed via app AND includes store-brand item
   - If true, apply "Free shipping" promotion
3. Check if order placed on weekend (Saturday/Sunday) AND via app AND subtotal ≥ CNY 200
   - If true, apply "Free shipping" promotion
4. If none of the above conditions are met, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order, using the first true condition
- Verify fact mapping to avoid overlapping condition triggers
- Subtotal threshold checks must exclude shipping and discounts
- "Regular customer" status explicitly negates membership-based conditions

Current observations and environment feedback always override this skill.