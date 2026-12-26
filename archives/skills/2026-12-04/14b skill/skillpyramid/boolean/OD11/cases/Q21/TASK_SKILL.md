# Evaluate Promotion Eligibility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on the order's six facts (a-f) and the ordered evaluation of conditions

## Possible Strategies
Evaluate conditions in order: 
1. (a AND b) → "Double points"
2. (c AND d) → "CNY 20 off"
3. (e OR f) → "Free shipping"
Default to "No promotion" if all conditions fail

## Retrieved Lessons
- check-merchandise-subtotal-for-cny20-off: Verifies CNY 200+ subtotal threshold
- OD-od11-h16: Evaluates app orders, weekend placements, and CNY 200 subtotal
- OD-od11-h06: Considers order channel validity for promotions

## Execution Checklist
1. Verify all six facts (a-f) from the order data:
   - a: prior_completed_orders = 0? (false)
   - b: membership_status = "Member"? (false)
   - c: order_channel = "App"? (true)
   - d: merchandise_subtotal ≥ CNY 200? (true)
   - e: product_brands include store-brand? (false)
   - f: order_day is Saturday/Sunday? (true)

2. Evaluate conditions in order:
   - Condition 1: (a AND b) → false (a and b are both false)
   - Condition 2: (c AND d) → true (c and d are both true)
   - Condition 3: (e OR f) → false (e is false, f is true but OR requires only one true)

3. Apply the first true condition:
   - Condition 2 is true → "CNY 20 off" promotion

## Cautions
- Membership status (b) and prior orders (a) invalidate condition 1
- Store-brand items (e) are absent but weekend order (f) is true
- Ensure conditions are evaluated strictly in order
- Default to "No promotion" only if all conditions fail

Current observations and environment feedback always override this skill.