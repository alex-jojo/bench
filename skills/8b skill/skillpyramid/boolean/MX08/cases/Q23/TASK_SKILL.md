# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, business impact, deadlines, and sender urgency using organizational policy conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) or no workaround (c) 
2. Evaluate deadlines (d) if higher conditions are false
3. Check for executive sender (e) or urgent request (f) if previous conditions are false
4. Default to P3 if none apply

## Retrieved Lessons
- **Condition 1**: (a AND b) OR c triggers P0 (service failure, customer impact, or no workaround)
- **Condition 2**: d triggers P1 (deadline) if higher conditions are false
- **Condition 3**: e OR f triggers P2 (executive sender or urgent request) if higher conditions are false
- **Default**: P3 if all conditions are false

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? ✅ Yes ("internal processing service has failed")
   - Is there customer impact (b)? ✅ Yes ("customer has confirmed their work is blocked")
   - Is there no workaround (c)? ✅ Yes ("currently no workaround available")
   - **Result**: Condition 1 is true → Assign **P0**

2. **Check Condition 2** (only if Condition 1 is false): 
   - Is there a deadline (d)? ✅ Yes ("delivery must be completed by 09:00 on November 10")
   - **Result**: Would trigger P1, but Condition 1 already applies

3. **Check Condition 3** (only if Conditions 1-2 are false): 
   - Is sender an executive (e)? ❌ No (Project Specialist)
   - Is there urgent request (f)? ✅ Yes ("This is urgent. Please act immediately")
   - **Result**: Would trigger P2, but Condition 1 already applies

4. **Default to P3** (only if all conditions are false): 
   - **Result**: Not applicable

## Cautions
- Condition order is critical: Service failure (a) overrides all lower conditions
- Urgent requests (f) only matter if higher conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)
- Executive senders (e) have higher priority than deadlines (d) but lower than service failures (a)

Current observations and environment feedback always override this skill.