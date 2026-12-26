# Promotion Selection Based on Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's promotion, using a fallback default if all conditions are false.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if the order includes a store-brand item (e) and subtotal ≥ CNY 200 (d) 
2. Verify if the order was placed on a weekend (f) 
3. Confirm if the customer placed the order through the app (c) 
Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- Use subtotal threshold (d) as a primary condition for "CNY 20 off" 
- Prioritize weekend orders (f) for "Double points" 
- Validate app-based orders (c) for potential promotions 
- Ensure conditions are evaluated in exact order to avoid misapplication

## Execution Checklist
1. Check if the order includes a store-brand item (e) and subtotal ≥ CNY 200 (d) → "CNY 20 off" 
2. If false, check if order was placed on weekend (f) → "Double points" 
3. If false, check if order placed through app (c) → "Free shipping" 
4. If all false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in exact order 
- Default applies only when all conditions fail 
- Ensure all six facts (a-f) are used once across conditions 
- Avoid condition overrides beyond sequential evaluation 

Current observations and environment feedback always override this skill.