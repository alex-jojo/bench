# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on service failure, customer impact, deadlines, and urgent requests according to organizational policy.

## Possible Strategies
1. Check for service failure with customer impact or no workaround (P0)
2. If not met, check for stated deadline (P1)
3. If no deadline, check for executive sender or explicit urgent request (P1)
4. Default to P3 if none apply

## Retrieved Lessons
- Use shared condition checks for P0 via `evaluate-condition-1` for service failure with customer impact or no workaround
- Executive senders (e) or urgent requests (f) trigger P1 when higher-priority conditions are not met
- Deadlines (d) are secondary to urgent requests (f) but override lower-priority conditions

## Execution Checklist
1. **Check for P0 conditions**: 
   - Is there a service failure (a) with customer impact (b)? 
   - Is there no workaround available (c)?
   - If (a AND b) OR c is true, assign **P0**
2. **Check for P1 conditions**: 
   - Is there a stated deadline (d)?
   - Is the sender an executive (e) or is there an explicit urgent request (f)?
   - If d is true, assign **P1**
   - If e OR f is true, assign **P1**
3. **Default to P3**: 
   - If none of the above conditions are met, assign **P3**

## Cautions
- Always evaluate P0 conditions first in the priority hierarchy
- Executive senders (e) and urgent requests (f) trigger P1 even without deadlines
- Ensure conditions are evaluated in strict order as defined by policy
- The email explicitly states "This is urgent" (f = true) and the sender is an executive (e = true), which triggers P1

Current observations and environment feedback always override this skill.