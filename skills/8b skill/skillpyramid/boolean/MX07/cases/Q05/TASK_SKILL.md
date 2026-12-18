# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role according to organizational policies.

## Possible Strategies
1. Check for explicit urgent request (f) first, which triggers P0
2. If no urgent request, evaluate service failure (a) for P0
3. If service failure absent, check customer impact (b) for P1
4. If no customer impact, check deadline (d) for P2
5. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **mx-mx07-h09**: Prioritize urgent requests (f) as P0, override other conditions
- **priority-evaluator**: Check service failure (a), business impact (b), and workaround (c) when f is absent
- **mx07-h05-priority**: Use customer impact (b) and deadlines (d) for P1

## Execution Checklist
1. **Check for explicit urgent request (f)**: 
   - Look for "urgent", "immediately", or "act now" in email content
   - If found, assign **P0**
2. **Evaluate service failure (a)**: 
   - Confirm service failure mentioned in email
   - If true, assign **P0**
3. **Assess customer impact (b)**: 
   - Verify if customer's work is affected
   - If true, assign **P1**
4. **Check for deadline (d)**: 
   - Identify any stated completion deadline
   - If present, assign **P2**
5. **Default to P3**: 
   - If none of the above conditions apply, assign **P3**

## Cautions
- Executive sender (e) may not always justify higher priority
- Service failure (a) without business impact (b) requires careful evaluation
- Deadline (d) must be explicitly stated
- No workaround (c) only matters if f, a, and b are false

Current observations and environment feedback always override this skill.