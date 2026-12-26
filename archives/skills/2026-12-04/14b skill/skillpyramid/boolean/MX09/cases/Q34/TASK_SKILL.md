# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency based on organizational policy involving service status, business impact, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check for deadline (d) or executive sender (e) → assign P1
3. If not, check for urgent request (f) → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Service failure + business impact + no workaround (a+b+c) triggers P0 regardless of other factors
- **MX-mx09-h02**: Deadlines (d) require P1 unless explicitly overridden by urgent request (f)
- **MX-mx09-h11**: Confirmed that a+b+c=TRUE triggers P0 even with executive sender (e) if no higher conditions apply
- **MX-mx09-h08**: P0 requires all three of a, b, and c to be true

## Execution Checklist
1. **Check P0 condition**: 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true → assign **P0**

2. **Check P1 condition** (if P0 not met):
   - Confirm deadline (d) is true OR sender is executive (e)
   - If true → assign **P1**

3. **Check P2 condition** (if P0/P1 not met):
   - Confirm urgent request (f) is true
   - If true → assign **P2**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Evaluation stops at the first true condition - do not skip higher priority checks
- Executive sender (e) only matters if no higher conditions apply
- Urgent request (f) only triggers P2 if higher conditions are false
- "Follow usual schedule" explicitly negates urgent request (f)
- Service failure (a) must be explicitly stated to trigger P0

Current observations and environment feedback always override this skill.