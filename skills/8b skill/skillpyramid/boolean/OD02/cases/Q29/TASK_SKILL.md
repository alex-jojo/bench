# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on the evaluation of order conditions in a fixed priority sequence.

## Possible Strategies
Evaluate conditions in the order of priority: subtotal ≥ CNY 200 (d) > store-brand item (e) > weekend order (f) > first order (a) > membership (b) > app channel (c). Apply the promotion corresponding to the first true condition. If none are true, apply "No promotion".

## Retrieved Lessons
- **od-od02-h09**: "Double points" requires both app channel (c) and subtotal ≥ CNY 200 (d) to be true.
- **od-od02-h12**: "Free shipping" applies to weekend orders (f) if no higher-priority conditions (d/e) are met.
- **condition-evaluation-order**: Conditions are strictly evaluated in the sequence d > e > f > a > b > c.

## Execution Checklist
1. **Check subtotal ≥ CNY 200 (d):**  
   - If true, apply "CNY 20 off" (regardless of other conditions).  
   - If false, proceed to next condition.  

2. **Check store-brand item (e):**  
   - If true, apply "Free shipping".  
   - If false, proceed to next condition.  

3. **Check weekend order (f):**  
   - If true, apply "Double points".  
   - If false, proceed to next condition.  

4. **Check first order (a):**  
   - If true, apply "Double points".  
   - If false, proceed to next condition.  

5. **Check membership (b):**  
   - If true, apply "Double points".  
   - If false, proceed to next condition.  

6. **Check app channel (c):**  
   - If true, apply "Double points".  
   - If false, apply "No promotion" as default.  

## Cautions
- **Condition priority**: Always follow d > e > f > a > b > c. Higher-priority conditions override lower ones.  
- **App channel requirement**: "Double points" requires both app channel (c) and subtotal ≥ CNY 200 (d) to be true.  
- **Weekend override**: "Free shipping" applies only if d/e are false.  
- **First order**: "Double points" applies if a is true and no higher-priority conditions are met.  
- **Membership**: "Double points" applies if b is true and no higher-priority conditions are met.  
- **No promotion**: Only if all conditions are false.  

Current observations and environment feedback always override this skill.