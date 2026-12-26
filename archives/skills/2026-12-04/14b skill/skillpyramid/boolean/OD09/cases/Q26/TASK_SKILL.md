# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on standardized condition priority: a AND b → d AND e → f AND c, defaulting to no promotion if none apply.

## Possible Strategies
Follow the shared promotion evaluation sequence:
1. Check if first-order member (a AND b)
2. Check if store-brand subtotal ≥ 200 (d AND e)
3. Check if weekend app-order (f AND c)
4. Default to no promotion if all fail

## Retrieved Lessons
- **evaluate-promotion-conditions**: Priority order is a AND b → d AND e → f AND c
- **od-od09-h02**: When a=true, c=true, d=true, the shared logic determines the promotion
- **od-od09-h12**: No promotion applies when b=true but d=false and e=false

## Execution Checklist
1. Map order attributes to facts:
   - a = (prior_completed_orders == 0) → false
   - b = (membership_status == "Member") → false
   - c = (order_channel == "App") → true
   - d = (subtotal ≥ 200) → true
   - e = (product_brands include store-brand) → true
   - f = (order_day is Saturday/Sunday) → false

2. Evaluate conditions in priority order:
   - Check if a AND b → false
   - Check if d AND e → true → apply "Free shipping"
   - If no conditions match, apply default "No promotion"

3. Select the first matching promotion from:
   - "Double points" (a AND b)
   - "Free shipping" (d AND e)
   - "CNY 20 off" (f AND c)
   - Default: "No promotion"

## Cautions
- Must follow strict condition evaluation order
- Ensure correct fact mapping (e.g., "Regular customer" ≠ "Member")
- Weekday orders (f=false) cannot trigger "CNY 20 off" even with app placement

Current observations and environment feedback always override this skill.