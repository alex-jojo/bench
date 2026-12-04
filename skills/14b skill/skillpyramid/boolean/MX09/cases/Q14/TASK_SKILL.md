# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational criteria involving service status, business impact, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict order of precedence:
1. **P0**: Service failure (a) + business impact (b) + no workaround (c)
2. **P1**: Deadline (d) OR executive sender (e)
3. **P2**: Urgent request (f)
4. **P3**: Default if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Establishes the strict hierarchical evaluation order (a+b+c > d/e > f > default)
- **MX-mx09-h13**: Confirms urgent requests (f) override lower conditions but not P0
- **MX-mx09-h02**: Clarifies deadlines (d) require P1 unless explicitly overridden by higher conditions
- **MX-mx09-h08**: Shows deadlines (d) trigger P2 only when service failure (a) is absent

## Execution Checklist
1. **Check for P0**: Confirm if all three conditions (a = service failure, b = business impact, c = no workaround) are true
2. **Check for P1**: If P0 not met, check if either d (deadline) or e (executive sender) is true
3. **Check for P2**: If P1 not met, check if f (urgent request) is explicitly stated
4. **Default to P3**: If none of the above conditions apply

## Cautions
- Evaluation stops at the first true condition; do not consider lower conditions once a higher one is satisfied
- Executive status (e) must be explicitly confirmed from sender role metadata
- Urgent requests (f) only trigger P2 if higher conditions (a+b+c, d/e) are false
- Deadlines (d) always trigger P1 unless overridden by P0 conditions

Current observations and environment feedback always override this skill.