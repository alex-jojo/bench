# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and default fallback using the shared evaluation logic.

## Possible Strategies
1. Check if the order is a first order (a) and apply "Double points" if true
2. If not, check if subtotal meets threshold (d) and apply "CNY 20 off"
3. If not, check for store-brand item (e) or weekend placement (f) and apply "Free shipping"
4. If all conditions fail, use default "No promotion"

## Retrieved Lessons
- First-order app customers with membership (a, b, c) get "Double points" (OD-od02-h19)
- Store-brand items (e) or weekend orders (f) get "Free shipping" (OD-od02-h12)
- Subtotal ≥200 (d) triggers "CNY 20 off" (Promotion-CNY20off-Conditions)
- Conditions must be evaluated in strict order (a → d → e)

## Execution Checklist
1. Confirm first order (a = true) - this order has prior_completed_orders = 0
2. Check if (a, b, c) are all true - this order has membership_status = "Member", order_channel = "App", and prior_completed_orders = 0
3. Apply "Double points" as the first true condition
4. Verify no conflicting conditions (e or f) override this result

## Cautions
- Conditions must be evaluated in exact order: a → d → e
- "Double points" takes precedence even if e or f are true
- Ensure all six facts (a, b, c, d, e, f) are uniquely assigned across conditions
- Do not apply "Free shipping" if a is true

Current observations and environment feedback always override this skill.