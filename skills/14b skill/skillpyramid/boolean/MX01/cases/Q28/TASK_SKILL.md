# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact + no workaround OR deadline)
3. Check for P2 (executive sender OR urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- From MX-mx01-h16: When service failure (a) is present but business impact (b) is false, P0 and P1 conditions fail. If no deadline (d) and no executive/urgent request (e/f), default to P3.
- From hierarchical-email-priority-evaluation: Conditions must be evaluated in strict sequence; workaround availability (¬c) can mitigate urgency but not override deadlines or executive requests.
- From MX-mx01-h20: Urgent request (f) alone can trigger P2 even without service failure or business impact.

## Execution Checklist
1. **Check P0 Conditions**: 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true, assign **P0**

2. **Check P1 Conditions**:
   - If P0 false, check if (b AND c) is true OR deadline (d) is true
   - If true, assign **P1**

3. **Check P2 Conditions**:
   - If P1 false, check if sender is executive (e) OR urgent request (f) is true
   - If true, assign **P2**

4. **Default to P3**:
   - If none of the above conditions apply, assign **P3**

## Cautions
- Conditions must be evaluated in strict order (P0 > P1 > P2 > P3)
- A workaround (¬c) can mitigate urgency but does not override deadlines (d) or executive requests (e)
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors
- The absence of business impact (b) or deadline (d) can prevent P0/P1 even with service failure (a)

Current observations and environment feedback always override this skill.