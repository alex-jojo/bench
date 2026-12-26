# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of service failures, business impact, and sender role.

## Possible Strategies
1. Check if (a AND b AND c) → P0 (highest priority)
2. If not, check if (d AND f) → P0 or (c AND d) → P1
3. If not, check if (e AND f) → P1 or f → P2
4. If not, check if d → P1 or e → P2
5. Default to P3 if no conditions apply

## Retrieved Lessons
- From mx-email-priority-evaluation-schema: When a service failure (a), business impact (b), and no workaround (c) all occur together, assign P0 immediately without considering other factors.
- From MX-mx02-h11: The combination of service failure (a), business impact (b), and no workaround (c) always triggers P0, regardless of other conditions.
- From MX-mx02-h04: A deadline (d) alone does not justify P1 unless paired with other urgent factors (a, b, c, e, or f).

## Execution Checklist
1. **Identify facts**:
   - a = Service failure (confirmed in email)
   - b = Business impact (confirmed in email)
   - c = No workaround (confirmed in email)
   - d = Deadline specified (not mentioned, assume false)
   - e = Executive sender (confirmed as COO)
   - f = Urgent action requested (explicitly stated)

2. **Evaluate conditions in order**:
   - Check if (a AND b AND c) is true → Assign **P0**
   - If false, check if (d AND f) is true → Assign **P0**
   - If false, check if (c AND d) is true → Assign **P1**
   - If false, check if (e AND f) is true → Assign **P1**
   - If false, check if f is true → Assign **P2**
   - If false, check if d is true → Assign **P1**
   - If false, check if e is true → Assign **P2**
   - If all false → Assign **P3**

3. **Final Decision**:
   - Since (a AND b AND c) is true, assign **P0** immediately.

## Cautions
- Always evaluate conditions in strict sequence (highest priority first).
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- A deadline (d) alone does not justify P1 unless paired with other urgent factors.
- The sender's role (e) must be explicitly evaluated (e.g., "Chief Operating Officer" qualifies as executive).

Current observations and environment feedback always override this skill.