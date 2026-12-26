# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) by evaluating six conditions in a predefined order, prioritizing service failure, customer impact, or no workaround over deadlines and urgent requests.

## Possible Strategies
1. **Check for P0 Conditions**: Evaluate if the email reports a service failure (a), customer impact (b), or no workaround (c). These conditions always override deadlines (d) and urgent requests (f).
2. **Check for P1 Conditions**: If no P0 conditions are met, evaluate for stated deadlines (d) or executive sender (e).
3. **Check for P2 Conditions**: If no P0/P1 conditions are met, evaluate for explicit urgent requests (f).
4. **Default to P3**: If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **priority-assignment-conditions**: Use the standardized six-condition evaluation framework to ensure consistent priority assignment.
- **mx-mx09-h16**: Recognize that customer blockage (b) with no workaround (c) defaults to P3 only when no other conditions apply.
- **priority-p0-triggers**: Prioritize service failure (a), customer impact (b), or no workaround (c) as absolute P0 triggers.
- **mx-mx09-h03**: Ensure executives (e) or urgent requests (f) only elevate priority when a/b/c are absent.

## Execution Checklist
1. **Check Condition 1**: 
   - Is the email reporting a service failure (a)? ✅ Yes
   - Is the customer's business affected (b)? ✅ Yes
   - Is there no workaround available (c)? ✅ Yes
   → **Assign P0** (a/b/c override all other conditions)

2. **Check Condition 2** (if Condition 1 fails): 
   - Is there a stated deadline (d)? ✅ Yes (November 10, 09:00)
   - Is the sender an executive (e)? ❌ No (Project Specialist)
   → Would assign P1, but Condition 1 already triggered P0

3. **Check Condition 3** (if Conditions 1-2 fail): 
   - Does the sender explicitly ask for urgent action (f)? ✅ Yes ("This is urgent. Please act immediately")
   → Would assign P2, but Condition 1 already triggered P0

4. **Default** (if all conditions fail): 
   - Assign P3 (not applicable here)

## Cautions
- **Absolute Priority**: Service failure (a), customer impact (b), or no workaround (c) always override deadlines (d) and urgent requests (f).
- **Ordered Evaluation**: Conditions must be evaluated strictly in sequence (a/b/c > d/e > f).
- **Executive Override**: Executives (e) or urgent requests (f) cannot elevate priority beyond P0 if a/b/c apply.

Current observations and environment feedback always override this skill.