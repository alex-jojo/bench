# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions for service failures, business impact, deadlines, and urgency requests according to the organization's policy.

## Possible Strategies
Evaluate the six boolean conditions (a-f) from the email content and apply the priority-evaluation-framework's hierarchical condition checks in strict order.

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Sequential condition checks with precedence rules (e.g., P0 requires a, b, c, and d all true).
- **priority-evaluation-framework**: Hierarchical condition evaluation for priority assignment (e.g., P1 triggered by e, d, or f being true).
- **MX-mx07-h12**: Urgency indicators (e.g., when f is true and b is true, even with c false and d false, assign P2).

## Execution Checklist
1. **Identify facts**:
   - a: Service failure (true)
   - b: Business impact (true)
   - c: No workaround (false)
   - d: Deadline stated (false)
   - e: Executive sender (true)
   - f: Urgent request (true)

2. **Evaluate conditions in strict sequence**:
   - **Condition 1**: a AND b AND c AND d → false (c and d are false)
   - **Condition 2**: e OR d OR f → true (e and f are true) → **Assign P1**
   - **Condition 4**: f → true (but condition 2 already triggered P1)

3. **Final Priority**: P1

## Cautions
- Must strictly follow condition evaluation order (condition 2 overrides condition 4).
- MX-mx07-h12 suggests P2 when f is true and b is true, but the priority-evaluation-framework's condition 2 takes precedence here.
- Default to P3 only when all conditions are false.

Current observations and environment feedback always override this skill.