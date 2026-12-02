# Promotion Determination Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating order conditions and applying the first true condition's promotion, defaulting to "No promotion" if all conditions fail.

## Possible Strategies
1. Evaluate conditions in the specified order: 
   - Check if the merchandise subtotal is ≥ CNY 200 (d)
   - Check if the order includes a store-brand item (e)
   - Check if the order was placed on Saturday or Sunday (f)
2. Apply the promotion associated with the first true condition
3. If all conditions are false, use the default "No promotion"

## Retrieved Lessons
- Use sequential condition evaluation as outlined in od-od10-h16
- Prioritize subtotal threshold (d) as a primary condition
- Ensure conditions are evaluated in the exact order specified

## Execution Checklist
- Verify the merchandise subtotal is ≥ CNY 200 (d) → True (218 CNY)
- Check if the order includes a store-brand item (e) → True
- Confirm order day is Saturday/Sunday (f) → False (Wednesday)
- Since condition d is true and evaluated first, apply "CNY 20 off" promotion
- If all conditions were false, default to "No promotion"

## Cautions
- Ensure conditions are evaluated in the exact order specified (d → e → f)
- Verify that each condition uses a unique fact from a-f
- Do not apply promotions based on conditions not explicitly included in the three ordered conditions
- The default "No promotion" only applies if all three conditions are false

Current observations and environment feedback always override this skill.