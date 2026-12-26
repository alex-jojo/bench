# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects a promotion by evaluating conditions in a fixed order using the condition-order-prioritization-schema, mapping met conditions to promotions while respecting priority ordering.

## Possible Strategies
1. Check if order meets first-priority condition (app + store-brand)
2. Verify second-priority condition (store-brand + weekend)
3. Confirm third-priority condition (first order + membership)
4. Apply default "No promotion" if all conditions fail

## Retrieved Lessons
- **od-od11-h18**: App + store-brand → "Double points" (prioritized over subtotal/day combinations)
- **od-od11-h07**: Store-brand + weekend → "Free shipping" (validated against other conditions)
- **od-od11-h13**: Unmet conditions → "No promotion" (default fallback)
- **condition-order-prioritization-schema**: Fixed condition order and promotion mapping framework

## Execution Checklist
1. **Check first-priority condition**: Is the order placed via app (c) and includes store-brand item (e)?  
   - Current order: c = false (Website), e = true → Condition false  
2. **Verify second-priority condition**: Does the order include store-brand item (e) and was placed on weekend (f)?  
   - Current order: e = true, f = true → Condition true → Apply "Free shipping"  
3. **Confirm third-priority condition**: Is this a first order (a) with membership (b)?  
   - Current order: a = true, b = true → Condition true (but superseded by earlier true condition)  
4. **Default fallback**: If all conditions fail, apply "No promotion"  

## Cautions
- Conditions must be evaluated in exact order: app/store-brand > store-brand/weekend > first order/membership  
- Ensure correct mapping between conditions and promotion labels  
- Validate feedback to confirm correctness of selected promotion  
- Subtotal/day conditions are secondary to app/store-brand combinations  

Current observations and environment feedback always override this skill.