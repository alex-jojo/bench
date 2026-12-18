# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's facts using sequential condition evaluation.

## Possible Strategies
Evaluate the three ordered conditions (subtotal ≥200, store-brand item, weekend) in sequence. Apply the first true condition's promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- Use shared condition evaluation for subtotal (d), store-brand (e), and weekend (f) checks.
- Apply "Double points" when store-brand (e) or subtotal (d) conditions are met.
- Prioritize conditions in the order: d → e → f.

## Execution Checklist
1. **Check subtotal (d):** Is the merchandise subtotal ≥ CNY 200?  
   - In this case: **No** (subtotal is 86 CNY).
2. **Check store-brand (e):** Does the order include a store-brand item?  
   - In this case: **Yes** (product_brands includes store-brand).
3. **Check weekend (f):** Was the order placed on Saturday/Sunday?  
   - In this case: **No** (order day is Wednesday).
4. **Apply promotion:** Since store-brand (e) is true, apply "Double points".

## Cautions
- Conditions must be evaluated in the exact order: d → e → f.
- Ensure correct mapping of facts to conditions.
- "Double points" is applied when store-brand (e) or subtotal (d) conditions are met via shared evaluation.
Current observations and environment feedback always override this skill.