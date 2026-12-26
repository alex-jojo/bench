# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on ordered conditions: membership/app status, store-brand items, and subtotal thresholds, with strict priority order.

## Possible Strategies
1. Check for Member/App status combination first (facts b and c)
2. Verify subtotal threshold (fact d) for CNY 20 off
3. Confirm weekend order (fact f) for free shipping
4. Default to no promotion if all conditions fail

## Retrieved Lessons
- od-od02-h13: Conditions must be evaluated in strict priority order (Member/App > subtotal > weekend)
- od-od02-h02: Member/App status triggers "Free shipping" when store-brand items are not involved
- check-subtotal-for-cny20-off: Subtotal validation is required for "CNY 20 off" promotion

## Execution Checklist
1. Confirm customer is a Member (b = true) and used the App (c = true)
   - If true, apply "Double points" promotion
2. Validate merchandise subtotal (d) using check-subtotal-for-cny20-off
   - If true, apply "CNY 20 off" promotion
3. Check if order was placed on Saturday/Sunday (f = true)
   - If true, apply "Free shipping" promotion
4. If all conditions fail, apply "No promotion" default

## Cautions
- Strictly follow condition evaluation order: Member/App status first, then subtotal, then weekend
- Do not apply multiple promotions simultaneously
- Default only applies when all conditions fail
- Store-brand items (e) are not directly evaluated in this priority sequence

Current observations and environment feedback always override this skill.