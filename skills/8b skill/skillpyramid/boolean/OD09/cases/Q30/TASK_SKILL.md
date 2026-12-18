# Promotion Evaluator with Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion by evaluating three ordered conditions using a shared condition evaluator, applying the first true condition's promotion. If all conditions are false, use the default "No promotion".

## Possible Strategies
1. Check if the order meets the "Double points" condition (app placement AND store-brand item)
2. If not, check if the order meets the "CNY 20 off" condition (weekend OR store-brand item)
3. If not, check if the order meets the "Free shipping" condition (subtotal ≥ CNY 200)
4. If none apply, default to "No promotion"

## Retrieved Lessons
- Use app placement (c) and store-brand item (e) for "Double points" promotion
- Prioritize weekend (f) or store-brand item (e) for "CNY 20 off" promotion
- Apply "Free shipping" when subtotal meets threshold (d)

## Execution Checklist
1. **Check Double points condition**: Is the order placed through the app (c) AND does it include a store-brand item (e)?  
   - Yes → Apply "Double points" promotion  
   - No → Proceed to next condition  

2. **Check CNY 20 off condition**: Is the order placed on a weekend (f) OR does it include a store-brand item (e)?  
   - Yes → Apply "CNY 20 off" promotion  
   - No → Proceed to next condition  

3. **Check Free shipping condition**: Is the subtotal ≥ CNY 200 (d)?  
   - Yes → Apply "Free shipping" promotion  
   - No → Proceed to default  

4. **Default**: If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order: Double points > CNY 20 off > Free shipping
- "No promotion" is only applied if all three conditions are false
- Ensure correct mapping of facts to conditions as defined in the task structure

Current observations and environment feedback always override this skill.