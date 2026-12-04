# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, deadlines, executive involvement, business impact, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence: check for critical failures first, then deadlines with executive involvement, then explicit urgency requests. Default to lowest priority if none apply.

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Condition evaluation order and priority mapping logic (e.g., P0 requires a, b, c, d all true; P1 triggered by e, d, or f).
- **priority-evaluation-framework**: Default priority handling and hierarchical checks (e.g., e (executive) or d (deadline) triggers P1 even without urgency request).

## Execution Checklist
1. **Check for P0**: If service failure (a), business impact (b), no workaround (c), and deadline (d) are all true → assign P0.
2. **Check for P1**: If sender is executive (e) OR deadline (d) OR explicit urgency request (f) is true → assign P1.
3. **Check for P1**: If business impact (b) AND no workaround (c) → assign P1.
4. **Check for P0**: If explicit urgency request (f) is true → assign P0.
5. **Check for P1**: If no workaround (c) AND deadline (d) → assign P1.
6. **Check for P1**: If business impact (b) is true → assign P1.
7. **Default**: If none apply → assign P3.

## Cautions
- Requires precise interpretation of "workaround available" and "usual schedule" phrasing to avoid misclassifying urgency requests.
- Executive sender (e) alone can trigger P1 even without urgency request (f) or deadline (d), but this may conflict with policies requiring explicit urgency for higher priority.
- Deadlines (d) are always counted but may be overridden by higher conditions.

Current observations and environment feedback always override this skill.