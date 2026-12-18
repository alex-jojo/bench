# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority under the organization's policy by evaluating service failure, customer impact, deadlines, and urgent requests.

## Possible Strategies
1. Check if (a AND b) OR c is true (service failure with customer impact or no workaround) → assign **P0**
2. If not, check if (b AND NOT c) is true (customer impact with workaround) → assign **P1**
3. If not, check if d (deadline) or e (executive sender) or f (urgent request) is true → assign **P2**
4. If none of the above, default to **P3**

## Retrieved Lessons
- **mx-mx12-h20**: Prioritize (a AND b) OR c for P0, then (b AND NOT c) for P1, overriding deadlines/urgent requests when applicable.
- **evaluate-condition-1**: Confirm P0 via (a AND b) OR c.
- **mx-mx12-h07**: Handle executive senders (e) or urgent requests (f) for P1 when P0 conditions are not met.
- **mx-mx12-h13**: Use P2 for executive/urgent triggers if no higher-priority conditions exist.

## Execution Checklist
1. **Check for P0**:  
   - Is there a service failure (a) with customer impact (b)?  
   - Is there no workaround (c)?  
   - **If yes**, assign **P0** and stop evaluation.

2. **Check for P1**:  
   - Is there customer impact (b) with a workaround (NOT c)?  
   - **If yes**, assign **P1** and override deadlines (d) or urgent requests (f).

3. **Check for P2**:  
   - Is there a stated deadline (d)?  
   - Is the sender an executive (e)?  
   - Is there an explicit urgent request (f)?  
   - **If any are true**, assign **P2**.

4. **Default to P3**:  
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Strict condition order**: Evaluate P0 > P1 > P2 > P3.  
- **Avoid overriding P0/P1**: Deadlines (d) only trigger P2 if P0/P1 conditions are false.  
- **Urgent requests (f)**: Explicitly stated urgent requests (e.g., "act immediately") trigger P2, not P1.  
- **Executive senders (e)**: Only trigger P1 if P0/P1 conditions are not met.  

Current observations and environment feedback always override this skill.