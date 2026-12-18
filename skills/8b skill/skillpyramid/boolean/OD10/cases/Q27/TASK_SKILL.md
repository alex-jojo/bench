# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation of order facts.

## Possible Strategies
Evaluate conditions in the order: store-brand item (e), weekend order (f), first-time order (a). Apply the first true condition's promotion. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- Use e (store-brand item) as the first condition to trigger "CNY 20 off"
- Verify conditions are evaluated in strict order
- Default to "No promotion" when all conditions fail

## Execution Checklist
1. Check if order includes store-brand item (e): 
   - Yes → Apply "CNY 20 off"
   - No → Proceed to next condition
2. Check if order was placed on weekend (f): 
   - Yes → Apply "Free shipping"
   - No → Proceed to next condition
3. Check if customer is a first-time order (a): 
   - Yes → Apply "Double points"
   - No → Default to "No promotion"

## Cautions
- Conditions must be evaluated in the specified order
- Ensure correct mapping of facts to conditions
- Verify promotions align with first true condition
- Default to "No promotion" only when all conditions fail

Current observations and environment feedback always override this skill.