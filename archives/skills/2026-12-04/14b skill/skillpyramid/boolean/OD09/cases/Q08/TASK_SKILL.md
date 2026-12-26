# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label for an order by evaluating three prioritized conditions using the shared evaluation logic.

## Possible Strategies
Evaluate conditions in strict priority order: 
1. a AND b (first-order member) → "Double points"
2. d AND e (store-brand subtotal ≥ CNY 200) → "Free shipping"
3. f AND c (weekend app order) → "CNY 20 off"
Default to "No promotion" if none apply.

## Retrieved Lessons
- od-od09-h02: First-order app users with ≥CNY200 subtotal trigger specific promotions, but only if condition 1 (a AND b) is met first
- od-od09-h13: Weekend app orders trigger "CNY 20 off" only if higher priority conditions fail
- od-od09-h12: Membership with low subtotal and no store-brand items defaults to no promotion

## Execution Checklist
1. Check if a (first order) AND b (member) are both true:
   - If true → apply "Double points"
2. Else, check if d (subtotal ≥ 200) AND e (store-brand item) are both true:
   - If true → apply "Free shipping"
3. Else, check if f (weekend) AND c (app order) are both true:
   - If true → apply "CNY 20 off"
4. If none of the above → apply "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order
- Each of the six facts (a-f) must be used exactly once across conditions
- The default is only applied when all three conditions fail
- Do not assume any facts not explicitly provided in the order data

Current observations and environment feedback always override this skill.