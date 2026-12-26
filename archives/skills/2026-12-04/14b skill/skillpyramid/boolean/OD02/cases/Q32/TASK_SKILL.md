# Promotion Selection Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts, applying conditions in priority order and defaulting to no promotion if none match

## Possible Strategies
Check conditions in sequence: 
1. First-order with subtotal ≥ CNY 200 (a AND d)
2. Store-brand item presence (e)
3. Weekend order via app (f AND c)
Apply first matching condition, default to no promotion if all fail

## Retrieved Lessons
- od-od02-h10: First-order-and-subtotal check for CNY 20 off (requires a=true and d=true)
- od-od02-h17: Store-brand-item check for free shipping (requires e=true)
- od-od02-h02: Weekend-and-app-channel check for free shipping (requires f=true and c=true)

## Execution Checklist
1. Confirm prior_completed_orders = 0 (a) and merchandise_subtotal ≥ 200 (d) for first condition
2. Check if product_brands include store-brand (e)
3. Verify order_day is weekend (f) and order_channel is app (c) for third condition
4. If none apply, select "No promotion" as default

## Cautions
- Conditions must be evaluated in strict priority order
- All six facts must be uniquely used across conditions
- Default is only applied when all conditions explicitly fail

Current observations and environment feedback always override this skill.