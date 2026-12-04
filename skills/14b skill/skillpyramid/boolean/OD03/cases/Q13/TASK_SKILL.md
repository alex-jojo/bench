# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions based on order facts (a-f) using priority conditions, defaulting to "No promotion" if no conditions are met.

## Possible Strategies
1. Check if any of the three priority conditions are satisfied using the six binary facts
2. Apply the promotion corresponding to the first true condition
3. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **promotion-application-logic**: Conditions must be evaluated in priority order with no fact reused across conditions
- **OD-od03-h13**: "Free shipping" may apply for app orders with subtotal ≥ CNY 200
- **OD-od03-h03**: Website orders with first-order status and membership may still get "No promotion"
- **OD-od03-h07**: "Double points" requires more than just first-order and app status

## Execution Checklist
1. Check condition 1: 
   - If (c AND d) = true → "Free shipping"
   - If (d AND e) = true → "Double points"
   - If (a AND b) = true → "CNY 20 off"
2. If condition 1 false, check condition 2:
   - If (f AND e) = true → "Free shipping"
   - If (b AND d) = true → "Double points"
   - If (a AND f) = true → "CNY 20 off"
3. If condition 2 false, check condition 3:
   - If (c AND e) = true → "Double points"
   - If (b AND f) = true → "Free shipping"
   - If (a AND d) = true → "CNY 20 off"
4. If all conditions false, apply default "No promotion"

## Cautions
- Membership status as "Regular customer" may block promotions even with other conditions met
- Website orders (not app) have different promotion eligibility
- Subtotal < CNY 200 eliminates most promotion options
- Third-party brands may disqualify brand-specific promotions

Current observations and environment feedback always override this skill.