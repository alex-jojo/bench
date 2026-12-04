# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label from four options based on six order facts and a priority hierarchy of three conditions

## Possible Strategies
Evaluate three ordered conditions in sequence using logical combinations of facts a-f. Apply the first matching condition or default if all fail.

## Retrieved Lessons
- OD-od06-h12: Free shipping applies when (d AND e) - subtotal ≥ 200 and store-brand item
- free-shipping-for-app-store-brand: Free shipping applies when (c AND e) - app placement and store-brand item
- od-od06-h05: Free shipping applies when (b AND f) - membership and weekend order

## Execution Checklist
1. Parse order facts:
   - a = false (prior orders = 2)
   - b = false (membership is "Regular customer")
   - c = true (order_channel = "App")
   - d = false (subtotal = 86 < 200)
   - e = false (third-party brands only)
   - f = true (order_day = "Saturday")

2. Evaluate conditions in priority order:
   - Condition 1: (d AND e) → Free shipping? No (d = false)
   - Condition 2: (b AND f) → Free shipping? No (b = false)
   - Condition 3: (c AND e) → Free shipping? No (e = false)

3. Default to "No promotion" when all conditions fail

## Cautions
- Conditions must be evaluated in strict priority order
- Default is only applied when all conditions explicitly fail
- Membership status (b) is false for "Regular customer"
- Subtotal (d) is below CNY 200 in this case

Current observations and environment feedback always override this skill.