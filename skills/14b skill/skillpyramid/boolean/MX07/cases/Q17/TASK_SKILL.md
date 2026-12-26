# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating three ordered conditions: service failure, business impact/deadline, and executive/urgent request.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Service failure (a) → P0
2. (Business impact + no workaround) OR deadline (d) → P1
3. Executive sender + urgent request (e AND f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Confirms evaluation must follow strict condition order with P0 > P1 > P2 > P3 hierarchy.
- **hierarchical-email-priority-rule-system**: Emphasizes that deadlines (d) alone are sufficient for P1.
- **MX-mx07-h15**: Highlights that executive sender (e) with deadline (d) but no service failure (a) or business impact (b) should still trigger P1 via condition 2.

## Execution Checklist
1. **Check for service failure** (a): If true, assign **P0** immediately.
2. **Evaluate condition 2**: 
   - If (b AND c) OR d is true → Assign **P1**.
   - In this case: d is true (deadline), so assign **P1**.
3. **Check for executive + urgent request** (e AND f): If true → Assign **P2**.
   - Here, e is true (executive) but f is false (no urgency request), so skip.
4. **Default to P3** only if all conditions fail.

## Cautions
- Deadline (d) alone is sufficient for **P1**; do not require business impact or workaround.
- Executive sender (e) **without** urgent request (f) does **not** trigger **P2**.
- Service failure (a) takes precedence over all other conditions.
- Always verify email content for explicit deadline statements (any date/time).

Current observations and environment feedback always override this skill.