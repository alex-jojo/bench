# Promotion Evaluation Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions for promotion eligibility based on order facts (a-f) and apply the first matching promotion or default.

## Possible Strategies
1. Parse order facts into boolean variables (a-f)
2. Evaluate conditions in sequence using fact combinations
3. Select first matching promotion label
4. Default to "No promotion" if no conditions match

## Retrieved Lessons
- The ordered-condition-promotion-evaluation pattern confirms conditions must be evaluated in sequence with mutually exclusive fact combinations
- OD-od02-h09 shows "Double points" requires (c AND d) - both false here (d=86 < 200)
- OD-od02-h18 confirms "CNY 20 off" requires (e AND d) - d is false
- OD-od02-h13 demonstrates "Free shipping" requires (c AND f) - f is false (Wednesday)
- All three primary conditions fail, triggering the default

## Execution Checklist
1. Verify a = true (prior_completed_orders = 0)
2. Confirm b = true (membership_status = "Member")
3. Check c = true (order_channel = "App")
4. Validate d = false (subtotal = 86 < 200)
5. Confirm e = true (product_brands includes store-brand)
6. Verify f = false (order_day = Wednesday)
7. Evaluate conditions in sequence:
   - Condition 1: (a AND d) → false (d fails)
   - Condition 2: (e AND d) → false (d fails)
   - Condition 3: (c AND f) → false (f fails)
8. Apply default "No promotion" when all conditions fail

## Cautions
- Must ensure each fact is used exactly once across conditions
- Environment feedback may require adjusting condition order
- Default only applies when all three conditions are explicitly false
- Avoid assuming untested condition combinations (e.g., a AND b)

Current observations and environment feedback always override this skill.