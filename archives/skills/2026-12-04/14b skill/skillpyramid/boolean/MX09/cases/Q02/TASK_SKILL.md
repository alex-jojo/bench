# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. **Check for P0**: Confirm if all three conditions (a: service failure, b: business impact, c: no workaround) are true.
2. **Check for P1**: If a deadline (d) is stated or sender is executive (e), assign P1.
3. **Check for P2**: If sender explicitly requests urgency (f) and no higher condition applies.
4. **Default to P3**: If none of the above apply.

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Hierarchical conditions (a+b+c → P0, d/e → P1, f → P2, default → P3) must be evaluated in order.
- **MX-mx09-h08**: Deadlines (d) trigger P2 only when service failure (a) is false.
- **MX-mx09-h02**: Deadlines (d) with no urgent request (¬f) map to P1, even with business impact (b) and no workaround (c).

## Execution Checklist
1. **Verify a, b, c**:
   - a: Service failure? (True)
   - b: Business impact? (False)
   - c: No workaround? (True)
   - **Result**: a+b+c = False (b is false)

2. **Check d or e**:
   - d: Deadline stated? (True)
   - e: Executive sender? (False)
   - **Result**: d/e = True → Assign **P1**

3. **Check f** (only if d/e is false):
   - f: Urgent request? (True)
   - **Result**: Not evaluated (higher condition already met)

4. **Default to P3** (only if all prior conditions false):
   - Not applicable here

## Cautions
- Ensure a, b, c, d, e, f are uniquely used across conditions.
- Deadlines (d) override lower conditions (e.g., f) unless a+b+c is true.
- Explicit non-urgent instructions (f = false) may override a+b+c in rare cases (see MX-mx09-h11).
- Sender role (e) must be explicitly stated as "executive" to trigger P1.

Current observations and environment feedback always override this skill.