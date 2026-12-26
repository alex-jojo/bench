# Promotion Selection via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion by evaluating three ordered conditions in sequence, applying the first true condition's promotion. Use the default if all conditions are false.

## Possible Strategies
1. Evaluate conditions in the specified order: 
   - Condition 1: Order placed through app (c) AND subtotal ≥ CNY 200 (d)
   - Condition 2: Includes store-brand item (e) AND order on weekend (f)
   - Condition 3: Customer has no prior orders (a) AND is a member (b)
2. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **od-od10-h16**: Apply "CNY 20 off" when subtotal (d) meets threshold first.
- **od-od10-h17**: Use "Free shipping" for (d AND e) and "Double points" for weekend (f).
- **od-od10-h03**: Apply "CNY 20 off" for new members (b) with no prior orders (a).

## Execution Checklist
1. **Check Condition 1**: Is the order placed through the app (c) AND subtotal ≥ CNY 200 (d)?  
   - Current state: c = true, d = true → Condition 1 is **true**.
2. **Apply Promotion**: If Condition 1 is true, select "CNY 20 off" (per od-od10-h16).  
   - **Promotion selected**: "CNY 20 off".
3. **Verify**: Confirm no higher-priority conditions override this result.  
   - No conflicting conditions are true.

## Cautions
- Conditions must be evaluated in the exact order specified.  
- Ensure "CNY 20 off" is the correct mapping for Condition 1.  
- If Condition 1 is false, proceed to Condition 2 (e AND f).  
- Default to "No promotion" only if all conditions fail.  

Current observations and environment feedback always override this skill.