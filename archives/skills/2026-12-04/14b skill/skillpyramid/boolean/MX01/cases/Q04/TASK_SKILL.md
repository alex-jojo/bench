# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, urgency, and sender role.

## Possible Strategies
Evaluate conditions in strict order: 1) Executive override (e), 2) Urgency with service impact (f + a/b/d), 3) Critical failure (a + b + c), 4) Deadline (d), 5) Workaround (c), 6) Default (P3). Higher conditions override lower ones.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Structured condition evaluation prioritizes executive override (e) and urgency (f) over deadlines (d) and workaround status (c).
- **MX-mx01-h03**: Confirms P0 when urgency (f) and business impact (b) are explicitly stated, even with a workaround (c).
- **MX-mx01-h20**: Clarifies that urgency (f) without a deadline (d) results in P2, not P1, unless higher conditions apply.

## Execution Checklist
1. **Check for Executive Override (e)**:
   - If sender is an executive (e = true), assign **P0** immediately.
2. **Check for Urgency with Service Impact (f + a/b/d)**:
   - If sender requests urgent action (f = true) and any of a, b, or d are true, assign **P0**.
   - If f = true but no a/b/d, assign **P2**.
3. **Check for Critical Failure (a + b + c)**:
   - If service failure (a), business impact (b), and no workaround (c) are all true, assign **P0**.
4. **Check for Deadline (d)**:
   - If d = true and no higher conditions apply, assign **P1**.
5. **Check for Workaround Availability (c)**:
   - If c = true and no higher conditions apply, assign **P2**.
6. **Default**:
   - If none of the above apply, assign **P3**.

## Cautions
- Strictly follow evaluation order; lower conditions (d, c) cannot override higher ones (e, f).
- Do not assume urgency (f) implies a deadline (d) unless explicitly stated.
- Default to P3 only when no conditions are explicitly met.

Current observations and environment feedback always override this skill.