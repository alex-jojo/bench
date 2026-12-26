# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on explicit conditions: service failure (a), business impact (b), workaround status (c), deadlines (d), sender role (e), and urgency requests (f).

## Possible Strategies
Evaluate conditions in strict order:
1. **P0**: If (a AND b AND NOT c) → service failure, business impact, and workaround exists
2. **P1**: If (c OR d) → no workaround or deadline exists
3. **P2**: If (e OR f) → executive sender or explicit urgency request
4. **P3**: Default if none apply

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Establishes strict evaluation order (P0 → P1 → P2 → P3) with explicit condition triggers.
- **Service-Failure-Business-Impact-No-Workaround-P0**: Highlights that P0 requires all three factors (a, b, ¬c) to be explicitly true, even if other urgency factors (e/f) are present.

## Execution Checklist
1. **Check for P0**:
   - Confirm service failure (a) is explicitly stated.
   - Confirm business impact (b) is explicitly stated.
   - Confirm workaround exists (¬c) is explicitly stated.
   - If all true, assign **P0** immediately.

2. **Check for P1** (if P0 not met):
   - Confirm no workaround (c) or deadline (d) is explicitly stated.
   - If either is true, assign **P1**.

3. **Check for P2** (if P0/P1 not met):
   - Confirm sender is executive (e) or urgency request (f) is explicitly stated.
   - If either is true, assign **P2**.

4. **Default to P3** if none of the above apply.

## Cautions
- **Strict Order**: P0 must be evaluated before P1, P2, or P3. Lower conditions (e.g., deadlines or urgency requests) cannot override higher ones.
- **Workaround Status**: P0 requires a workaround to exist (¬c). If no workaround (c is true), P0 is not applicable, and P1 may be triggered.
- **Urgency Requests**: An explicit request for urgency (f) only triggers P2 if no higher conditions (P0/P1) are met.

Current observations and environment feedback always override this skill.