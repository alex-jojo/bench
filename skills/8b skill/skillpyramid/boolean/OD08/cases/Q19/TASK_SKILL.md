# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the order's conditions and facts.

## Possible Strategies
Evaluate the order's conditions in sequence. The first true condition determines the promotion. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **Condition Order**: Check for (a and b and c) first, then (d and e), then (f). 
- **Fact Usage**: All six facts (a, b, c, d, e, f) are used exactly once across conditions.
- **Feedback Handling**: Incorrect labels (e.g., "Double points") rule out specific promotions, narrowing the options.

## Execution Checklist
1. **Check Conditions**: 
   - **Condition 1**: (a and b and c) → "Double points" (but feedback rules this out).
   - **Condition 2**: (d and e) → "CNY 20 off" (but e is false here).
   - **Condition 3**: (f) → "Free shipping".
2. **Apply Promotion**: 
   - Since "Double points" is invalid, evaluate next conditions.
   - The subtotal (d = 218) meets the threshold for "CNY 20 off".
   - No store-brand items (e = false) and Saturday (f = true) do not override d.
3. **Default**: If all conditions fail, use "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order. 
- Verify that all facts are used exactly once across conditions. 
- Feedback invalidates specific labels, so focus on remaining options.

Current observations and environment feedback always override this skill.