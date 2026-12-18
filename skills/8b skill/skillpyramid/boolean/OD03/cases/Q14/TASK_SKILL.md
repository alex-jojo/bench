# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on evaluated conditions in a specific order.

## Possible Strategies
Evaluate the three conditions sequentially using the facts from the order. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **Condition Prioritization**: Evaluate conditions in the order: (a OR b) → "Double points", (c OR d) → "CNY 20 off", (e OR f) → "Free shipping".
- **Fact Usage**: Each fact (a, b, c, d, e, f) is used exactly once across the three conditions.
- **Default Fallback**: If all conditions are false, apply "No promotion".

## Execution Checklist
1. **Check Condition 1**: Is (a OR b) true?  
   - a = prior orders 0 (True)  
   - b = membership "Member" (True)  
   - **Result**: True → Apply "Double points".

2. **If Condition 1 Fails**: Check Condition 2: Is (c OR d) true?  
   - c = order through app (True)  
   - d = subtotal ≥200 (True)  
   - **Result**: True → Apply "CNY 20 off".

3. **If Condition 2 Fails**: Check Condition 3: Is (e OR f) true?  
   - e = store-brand item (True)  
   - f = Saturday (False)  
   - **Result**: True → Apply "Free shipping".

4. **If All Conditions Fail**: Apply default "No promotion".

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure each fact is used exactly once across conditions.
- The default "No promotion" applies only if all conditions are explicitly false.
- Feedback rules out incorrect labels but does not confirm the correct one directly.

Current observations and environment feedback always override this skill.