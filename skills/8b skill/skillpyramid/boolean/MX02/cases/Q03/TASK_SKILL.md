# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by assessing service failure, deadlines, executive involvement, and urgent requests using a standardized condition-checking process to assign P0-P3.

## Possible Strategies
1. Extract facts from the email content:
   - **a (service failure)**: "internal processing service has failed and has not yet recovered" → **true**
   - **b (business impact)**: "customer has confirmed that their work is proceeding normally and is unaffected" → **false**
   - **c (no workaround)**: "we have verified that a workaround is available for this request" → **false**
   - **d (deadline)**: "delivery must be completed by 09:00 on November 10" → **true**
   - **e (executive sender)**: "sender is Chief Operating Officer" → **true**
   - **f (urgent request)**: "Please follow up on the usual schedule" → **false** (request to follow usual schedule negates urgency)

2. Apply conditions in sequence:
   - **Condition 1**: `(a AND b) OR (d AND e)` → `(true AND false) OR (true AND true)` → **true** (d AND e)
   - **Priority**: **P0** (first true condition)

## Retrieved Lessons
- **mx-email-priority**: Prioritize emails with deadlines and executive involvement (P0).
- **condition-priority-evaluation**: Conditions are evaluated in fixed order, with `(d AND e)` triggering P0.
- **mx-email-deadline-priority**: Explicit deadlines (d) and executive senders (e) combine to override other factors.

## Execution Checklist
- Confirm **d (deadline)** and **e (executive sender)** are both true.
- Verify **f (urgent request)** is false due to "usual schedule" instruction.
- Apply **P0** as the first true condition (d AND e).

## Cautions
- Do not override **P0** if conditions (d AND e) are met, even if other factors (e.g., f) suggest urgency.
- Ensure **f** is explicitly false when the sender requests adherence to the usual schedule.
- Default to **P3** only if all conditions (a, d, e) are false.

Current observations and environment feedback always override this skill.