# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, deadline, or executive sender status.

## Possible Strategies
Evaluate the email for:
1. Service failure (a): "internal processing service has failed"
2. Deadline (d): "delivery must be completed by 09:00 on November 10"
3. Executive sender (e): "sender is an executive"

If any condition is true, assign P0. If none are true, assign P3.

## Retrieved Lessons
- **MX-mx02-h07**: Deadline (d) triggers P0 if true.
- **MX-mx02-h10**: Deadline (d) is a critical condition for P0.
- **MX-mx02-h04**: Deadline (d) leads to P0 when no higher-priority conditions are met.

## Execution Checklist
1. **Check for service failure (a)**: Does the email mention a failed service?
   - Yes → Assign P0.
   - No → Proceed to next check.
2. **Check for deadline (d)**: Does the email specify a deadline?
   - Yes → Assign P0.
   - No → Proceed to next check.
3. **Check for executive sender (e)**: Is the sender an executive?
   - Yes → Assign P0.
   - No → Assign P3.

## Cautions
- The three conditions (a, d, e) are evaluated in order. The first true condition determines the priority.
- The default (P3) applies only when none of the three conditions are true.
- Customer impact (b) or no workaround (c) are not part of the three conditions and do not affect the priority.
- Urgent requests (f) are not part of the three conditions and are handled by the default.

Current observations and environment feedback always override this skill.