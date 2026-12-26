# Promotion Logic Applier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label based on ordered conditions using fact checks and retrieved validation logic

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for CNY 20 off (first order + subtotal ≥200)
2. Verify free shipping (store-brand item or weekend order)
3. Confirm double points (Member + app order)
Use default if all conditions fail

## Retrieved Lessons
- od-od02-h10: Apply CNY 20 off for first-time customers with sufficient subtotal
- check-subtotal-for-cny20-off: Validate merchandise subtotal threshold
- od-od02-h17: Use store-brand item check for free shipping

## Execution Checklist
1. Check if this is the customer's first order (prior_completed_orders = 0) AND merchandise subtotal ≥ CNY 200
   - If true: Apply "CNY 20 off"
2. Check if order contains store-brand item OR was placed on weekend
   - If true: Apply "Free shipping"
3. Check if customer is Member AND order placed through app
   - If true: Apply "Double points"
4. If none of above conditions are met: Apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order, using first-matching rule
- Ensure facts are mutually exclusive across conditions
- Default only applies when all three conditions are false
- Order channel "Website" overrides app-based promotions

Current observations and environment feedback always override this skill.