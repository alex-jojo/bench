# Promotion Chooser by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the applicable promotion by evaluating three prioritized conditions in sequence using the condition-order-evaluator framework, applying the first true condition's associated promotion. If none match, use the default option.

## Possible Strategies
1. Evaluate the first condition (first order + app + subtotal threshold) using facts a, c, and d.
2. If false, check the second condition (store-brand item + weekend purchase) using facts e and f.
3. If false, check the third condition (membership status) using fact b.
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **od-od09-h06**: Use app (c) and store-brand (e) conditions for "Double points".
- **od-od09-h13**: Prioritize store-brand (e) or weekend (f) for "CNY 20 off".
- **od-od09-h08**: Apply "CNY 20 off" when subtotal (d) meets threshold.

## Execution Checklist
1. **Check first condition**: Is the order the customer's first (a), placed via app (c), and subtotal ≥ CNY 200 (d)?  
   - All three facts are true (a: true, c: true, d: true).  
   - **Promotion**: "Double points" (from od-od09-h06).  
2. **If first condition fails**, check second condition: Does the order include a store-brand item (e) or was it placed on a weekend (f)?  
   - e is true (store-brand item), f is false (Wednesday).  
   - **Promotion**: "CNY 20 off" (from od-od09-h13).  
3. **If second condition fails**, check third condition: Is the membership status "Member" (b)?  
   - b is false (Regular customer).  
4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct priority order (a/c/d → e/f → b).  
- Verify that each fact (a-f) is used exactly once across the three conditions.  
- Handle cases where none of the three conditions are met by defaulting to "No promotion".  
- The default "No promotion" only applies if all conditions are false.  
Current observations and environment feedback always override this skill.