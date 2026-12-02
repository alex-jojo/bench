# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition among three ordered criteria or the default promotion.

## Possible Strategies
Evaluate the three conditions in sequence. The first true condition determines the promotion. If all are false, apply the default. Use the provided facts to identify which condition is met first.

## Retrieved Lessons
- **OD-od05-h20**: Conditions likely evaluate app usage (c), subtotal (d), and Saturday (f) in sequence. Feedback rules out "Double points", suggesting "Free shipping" (d) or "CNY 20 off" (e/f) as valid options.
- **OD-od05-h15**: The first true condition (e.g., a: no prior orders) directly triggers a promotion. Feedback invalidates "CNY 20 off", narrowing options.
- **OD-od05-h14**: Store-brand items (e) or weekend orders (f) may override other conditions. "Double points" was ruled out, leaving "CNY 20 off" or "Free shipping" as possibilities.

## Execution Checklist
1. **Check Condition 1**: Is the order placed via the app (c)?  
   - If **true**, evaluate if "Double points" is valid. Feedback rules this out, so proceed to next condition.  
2. **Check Condition 2**: Is the subtotal ≥ CNY 200 (d)?  
   - If **true**, apply "Free shipping" (default for d).  
3. **Check Condition 3**: Does the order include a store-brand item (e) or was it placed on Saturday (f)?  
   - If **true**, apply "CNY 20 off" (e) or "Free shipping" (f).  
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Feedback rules out "Double points", so focus on d (subtotal) or e/f (store-brand/weekend).  
- Ambiguity remains if conditions are ordered differently (e.g., e before d). Prioritize d (subtotal) as the most reliable trigger.  
- Ensure the first true condition is evaluated before others to avoid misapplication.  

Current observations and environment feedback always override this skill.