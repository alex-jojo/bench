# Promotion Eligibility Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six facts (a-f) and three prioritized conditions, selecting the first matching promotion or defaulting to "No promotion"

## Possible Strategies
Check conditions in strict priority order:
1. (b AND c) → "Double points"
2. (a AND d) → "CNY 20 off"
3. (e AND f) → "Free shipping"
Default to "No promotion" if all conditions fail

## Retrieved Lessons
- OD-od11-h16: Evaluates member status, weekend placement, and subtotal thresholds
- check-merchandise-subtotal-for-cny20-off: Verifies CNY 200 subtotal requirement
- OD-od11-h10: Considers first-time orders and channel specifics

## Execution Checklist
1. Confirm membership status (b) and order channel (c) for first condition
   - If both true, apply "Double points"
2. Check if first order (a) and merchandise subtotal ≥ CNY 200 (d)
   - If both true, apply "CNY 20 off"
3. Validate store-brand item presence (e) and weekend placement (f)
   - If both true, apply "Free shipping"
4. If none of the above conditions are met, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order
- All six facts (a-f) are uniquely used across conditions
- Subtotal check (d) must be explicitly verified against CNY 200 threshold
- Order channel (c) is critical for "Double points" promotion
- Store-brand item (e) and weekend placement (f) are required for "Free shipping"

Current observations and environment feedback always override this skill.