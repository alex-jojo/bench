# Promotion Conditional Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on sequential condition evaluation of order attributes.

## Possible Strategies
1. Evaluate conditions in the order: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
2. Apply the first true condition's mapped promotion
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Conditions must be evaluated in exact order (a → b → c → d → e → f)
- "CNY 20 off" applies when app (c) or subtotal ≥200 (d) is the first true condition
- Store-brand (e) and Saturday (f) combinations trigger "CNY 20 off" but require validation
- First-time members (a) with store-brand items (e) default to "No promotion" if no other conditions apply

## Execution Checklist
1. Check if the order is the customer's first order (a): 
   - Yes → Consider "Double points" promotion
2. If a is false, check membership status (b): 
   - Member → Consider "CNY 20 off" or other promotions
3. If b is false, check app usage (c): 
   - App → Apply "CNY 20 off"
4. If c is false, check subtotal ≥200 (d): 
   - ≥200 → Apply "CNY 20 off"
5. If d is false, check store-brand (e) and Saturday (f): 
   - Both true → Apply "CNY 20 off" (with validation)
6. If all conditions fail, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order; skipping or reordering invalidates results
- "CNY 20 off" requires explicit validation when store-brand/Saturday conditions are met
- "Double points" is only applicable for first-time orders (a)
- Default to "No promotion" only when all conditions are explicitly false
- Feedback about "CNY 20 off" invalidity must be handled separately