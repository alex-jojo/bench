# Evaluate Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three prioritized conditions using the six order facts (a-f).

## Possible Strategies
Evaluate conditions in strict priority order: 
1. a AND b → "Double points"
2. d AND e → "Free shipping"
3. f AND c → "CNY 20 off"
Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **od-od09-h02**: When a=true, c=true, d=true, delegate to shared promotion evaluation logic
- **evaluate-promotion-conditions**: Use ordered evaluation of a AND b → d AND e → f AND c
- **od-od09-h12**: Confirm "No promotion" when membership is false and subtotal < CNY 200

## Execution Checklist
1. Check if a (first order) AND b (member) are both true → apply "Double points"
2. If not, check if d (subtotal ≥ 200) AND e (store-brand item) are both true → apply "Free shipping"
3. If not, check if f (weekend) AND c (app-order) are both true → apply "CNY 20 off"
4. If none apply, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order
- Each of the six facts (a-f) must be used exactly once across conditions
- Avoid assuming direct fact-to-label mappings without explicit condition definitions

Current observations and environment feedback always override this skill.