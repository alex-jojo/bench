# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender authority using ordered conditions.

## Possible Strategies
1. Check for service failure (a) or (business impact + no workaround) (b AND c) for P0
2. Evaluate deadlines (d) for P1
3. Check for executive sender (e) or urgent request (f) for P2
4. Default to P3 if none apply

## Retrieved Lessons
- **Condition 1**: Service failure (a) or (business impact + no workaround) (b AND c) triggers P0
- **Condition 2**: Deadline (d) triggers P1 regardless of business impact
- **Condition 3**: Executive sender (e) or urgent request (f) triggers P2
- **Default**: P3 if all conditions are false

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? 
   - Are both business impact (b) and no workaround (c) true?
   - If yes → **P0**
2. **Check Condition 2**: 
   - Is there a stated deadline (d)? 
   - If yes → **P1**
3. **Check Condition 3**: 
   - Is the sender an executive (e)? 
   - Is there an explicit urgent request (f)? 
   - If yes → **P2**
4. **Default**: If all conditions are false → **P3**

## Cautions
- Evaluate conditions in strict order: P0 > P1 > P2 > P3
- Deadline (d) overrides business impact (b) in Condition 2
- Executive sender (e) takes precedence over urgent request (f) in Condition 3
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once across conditions

Current observations and environment feedback always override this skill.