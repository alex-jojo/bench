# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact + no workaround or deadline)
3. Check for P2 (executive sender or urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Structured hierarchy for P0-P3 determination
- **priority-evaluation-framework**: Condition sequence for P0 (service+impact+no workaround), P1 (impact+deadline/no workaround), P2 (executive/urgent)
- **MX-mx01-h20**: Urgent request overrides default priority even without critical failure indicators

## Execution Checklist
1. **Check P0 conditions**:
   - Confirm service failure (a = true)
   - Confirm business impact (b = true)
   - Confirm no workaround (c = true)
   - If all true, assign **P0**

2. **Check P1 conditions**:
   - If P0 false, check if (b = true AND c = true) OR deadline (d = true)
   - If true, assign **P1**

3. **Check P2 conditions**:
   - If P1 false, check if sender is executive (e = true) OR explicit urgent request (f = true)
   - If true, assign **P2**

4. **Default to P3** if none of the above apply

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Do not assume missing information (e.g., absence of deadline means d = false)
- Verify explicit urgency requests (f = true) even without critical failure indicators
- A workaround (c = false) can mitigate urgency but does not override deadlines or executive requests

Current observations and environment feedback always override this skill.