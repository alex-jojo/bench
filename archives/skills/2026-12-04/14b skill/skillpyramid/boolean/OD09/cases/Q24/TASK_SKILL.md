# Evaluate Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on customer order facts (a-f) according to a strict priority sequence: first-order member status (a AND b), then store-brand subtotal (d AND e), then weekend app-order (f AND c), defaulting to no promotion if all fail.

## Possible Strategies
Evaluate conditions in priority order using shared promotion evaluation logic:
1. Check if first-order member (a AND b)
2. Verify subtotal and store-brand item (d AND e)
3. Confirm weekend app-order (f AND c)
4. Default to no promotion if all conditions fail

## Retrieved Lessons
- "evaluate-promotion-conditions" provides the priority order of conditions to evaluate
- "od-od09-h12" confirms "No promotion" when membership is true but subtotal < CNY 200 and no store-brand items
- "od-od09-h02" handles first-order app-placed orders with sufficient subtotal

## Execution Checklist
1. Map order facts to variables:
   - a = false (prior_completed_orders = 2)
   - b = true (membership_status = "Member")
   - c = false (order_channel = "Website")
   - d = false (subtotal = 86 < 200)
   - e = false (product_brands = "Third-party brands only")
   - f = true (order_day = "Saturday")

2. Evaluate conditions in priority order:
   - Check if a AND b → false AND true = false
   - Check if d AND e → false AND false = false
   - Check if f AND c → true AND false = false

3. Apply default promotion "No promotion" when all conditions fail

## Cautions
- Must strictly follow condition evaluation order
- Ensure accurate fact mapping to variables
- Handle default case properly when all conditions fail

Current observations and environment feedback always override this skill.