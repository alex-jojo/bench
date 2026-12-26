# Promotion Assignment Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the first valid promotion based on order conditions evaluated in sequence. If no conditions are met, default to "No promotion".

## Possible Strategies
1. Check conditions in order: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend).
2. Apply the promotion associated with the first true condition.
3. If no conditions are true, apply "No promotion".

## Retrieved Lessons
- **Condition-based-promotion-assignment**: Evaluates conditions in sequence to apply the first true condition's promotion.
- **OD-od02-h10**: "CNY 20 off" for subtotal ≥ 200.
- **OD-od02-h11**: "Double points" for store-brand + weekend.
- **OD-od02-h12**: "Free shipping" for app + store-brand.

## Execution Checklist
1. **Check a (first order)**: Prior completed orders is 2 → false.
2. **Check b (membership)**: Membership status is "Regular customer" → false.
3. **Check c (app placement)**: Order channel is "Website" → false.
4. **Check d (subtotal ≥ 200)**: Subtotal is 86 → false.
5. **Check e (store-brand item)**: Product brands are "Third-party brands only" → false.
6. **Check f (weekend)**: Order day is "Saturday" → true.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure each condition uses distinct facts from the six provided (a-f).
- If no conditions are met, default to "No promotion".
- Verify that the first true condition's promotion is correctly mapped.
- Avoid conflating conditions that share the same fact (e.g., store-brand item in multiple conditions).

Current observations and environment feedback always override this skill.