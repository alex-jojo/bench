# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority to emails reporting service failures with customer business impact.

## Possible Strategies
Evaluate conditions in order (a: service failure, d: deadline, e: sender is executive) and apply the first true condition. If none are true, use the default (b: customer business affected, c: no workaround, f: urgent action).

## Retrieved Lessons
- **email-priority-determination**: Condition evaluation workflow with sender role integration.
- **MX-mx01-h18**: Sender role (e) overrides all other conditions.
- **MX-mx01-h11**: Default handling when no conditions apply.

## Execution Checklist
1. **Check sender role (e)**: The sender is a Project Specialist, not an executive → **e = false**.
2. **Evaluate condition a (service failure)**: The email states the internal processing service has failed → **a = true**.
3. **Apply priority based on first true condition**: Since **a = true**, priority is **P0**.
4. **Verify urgency (f)**: The sender explicitly asks for immediate action ("This is urgent. Please act immediately...") → **f = true**, but this is not part of the priority calculation in this skill.
5. **Confirm deadline (d)**: The email mentions a deadline of 09:00 on November 10 → **d = true**, but this is not part of the priority calculation in this skill.

## Cautions
- Conditions must be evaluated in strict order (a → d → e).
- Default applies only when all three conditions (a, d, e) are false.
- Sender role (e) and urgency (f) are explicitly checked but not part of the priority calculation in this skill.
- Current observations and environment feedback always override this skill.