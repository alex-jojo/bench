# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent request.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the email states a deadline (d). If true, assign P0.
3. If not, check if the sender is an executive (e). If true, assign P1.
4. If not, check if the sender explicitly asks for urgent action (f). If true, assign P2.
5. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx11-h17**: Service failure (a) directly triggers P0 priority.
- **MX-mx11-h05-revised**: Executive sender (e) with no other conditions triggers P2, but only if a, b, c, d are false.
- **executive-urgent-priority-override**: Overrides P0-P3 when e and f are true with a, b, c, d false.

## Execution Checklist
- **Check a (service failure)**: The email states "internal processing service has failed" → **True**.
- **Check d (deadline)**: The email specifies "delivery must be completed by 09:00 on November 10" → **True**.
- **Check e (executive sender)**: Sender is "Chief Operating Officer" → **True**.
- **Check f (urgent request)**: The email says "Please follow up on the usual schedule" → **False** (no explicit urgent request).

## Cautions
- Service failure (a) takes precedence over deadlines (d) and executive status (e).
- Executive urgency override (e and f true) only applies when a, b, c, d are false.
- Deadline (d) alone does not override service failure (a) in this framework.
- The sender's role as an executive (e) does not independently trigger P0 unless a is true.

Current observations and environment feedback always override this skill.