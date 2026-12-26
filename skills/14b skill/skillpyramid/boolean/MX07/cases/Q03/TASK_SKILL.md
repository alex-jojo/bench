# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating service failures, business impact, deadlines, and executive urgency requests in a strict priority hierarchy.

## Possible Strategies
1. Check for service failure (a) first - if true, assign P0 immediately.
2. If no service failure, check for business impact + no workaround (b AND c) or deadline (d) - assign P1.
3. If no higher conditions apply, check for executive sender + urgent request (e AND f) - assign P2.
4. Default to P3 if none of the above apply.

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Confirms service failure (a) takes precedence over all other conditions.
- **hierarchical-email-priority-rule-system**: Validates deadline (d) alone is sufficient for P1.
- **MX-mx07-h15**: Clarifies that executive sender (e) with deadline (d) but no service failure (a) defaults to P3.

## Execution Checklist
1. **Check for service failure (a)**:
   - If true → Assign **P0** (highest priority).
   - If false → Proceed to next condition.

2. **Evaluate business impact/deadline (b/c/d)**:
   - If (b AND c) is true OR d is true → Assign **P1**.
   - If only d is true (deadline) → Assign **P1** (deadline alone is sufficient).

3. **Check for executive urgency (e/f)**:
   - If e (executive) AND f (urgent request) → Assign **P2**.
   - If only e is true → Do **not** assign P2 (requires explicit urgency request).

4. **Default case**:
   - If none of the above apply → Assign **P3** (lowest priority).

## Cautions
- Service failure (a) always overrides all other conditions.
- Deadline (d) alone is sufficient for P1, even without business impact.
- Executive sender (e) **without** explicit urgency (f) does **not** trigger P2.
- The presence of a workaround (NOT c) does **not** negate a deadline (d) for P1.
- Always evaluate conditions in strict order (a → b/c/d → e/f → default).

Current observations and environment feedback always override this skill.