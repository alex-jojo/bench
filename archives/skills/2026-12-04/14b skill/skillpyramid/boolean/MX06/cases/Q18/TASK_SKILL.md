# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six factual conditions in strict hierarchical order: service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f).

## Possible Strategies
Evaluate conditions in this strict sequence:
1. **P0**: If service failure (a) AND business impact (b) are both true
2. **P1**: If deadline (d) AND urgent request (f) are both true (unless P0 applies)
3. **P2**: If executive sender (e) is true, OR business impact (b) with no workaround (c), OR deadline (d) with urgent request (f) (unless P0/P1 applies)
4. **P3**: Default if none of the above conditions are met

## Retrieved Lessons
- From **email-priority-hierarchical-evaluation**: P0 applies when both service failure and business impact are confirmed, regardless of other factors.
- From **MX-mx06-h10**: A service failure (a) with a deadline (d) and urgent request (f) triggers P0 even if business impact (b) is not explicitly confirmed.
- From **MX-mx06-h04**: When a and b are true but c is false (workaround exists), P0 remains valid unless explicitly overridden by feedback.

## Execution Checklist
1. **Parse email content** for explicit mentions of:
   - Service failure (a)
   - Business impact (b)
   - Workaround availability (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)
2. **Check condition hierarchy**:
   - If **a AND b** are true → Assign **P0**
   - Else if **d AND f** are true → Assign **P1**
   - Else if **e is true OR (b AND c) OR (d AND f)** → Assign **P2**
   - Else → Assign **P3**
3. **Validate against email content**:
   - Confirm service failure (a) is explicitly stated
   - Verify business impact (b) is confirmed by customer
   - Check for workaround availability (c) explicitly mentioned
   - Ensure deadline (d) is explicitly stated (e.g., "must be completed by 09:00 on November 10")
   - Confirm sender role (e) is executive (e.g., CTO, COO)
   - Check for urgent request (f) like "urgent action required" or "immediate attention needed"

## Cautions
- **Strict hierarchy**: Earlier conditions override later ones (P0 > P1 > P2 > P3)
- **Workaround availability (c)**: If explicitly stated, it may disqualify P2 conditions involving business impact (b)
- **Executive sender (e)**: Only applies if sender role is explicitly listed as executive (e.g., CTO, COO)
- **Urgent request (f)**: Must be explicitly stated (e.g., "urgent action required") – "follow usual schedule" negates f
- **Deadline (d)**: Any explicitly stated deadline counts, even if distant (e.g., "must be completed by 09:00 on November 10")

Current observations and environment feedback always override this skill.