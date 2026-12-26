# Email Priority Evaluation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured hierarchy of conditions involving service failure, business impact, workaround availability, deadlines, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict priority order: 
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline + urgent request or business impact + deadline (P1)
3. Check for executive sender or deadline (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms P0 requires a + b + c (service failure, business impact, no workaround)
- **MX-mx08-h06**: Urgent deadlines with customer impact override workaround availability
- **MX-mx08-h18**: Blocked work + no workaround = P0 regardless of other factors

## Execution Checklist
1. Confirm service failure (a) is reported in email body
2. Verify customer business impact (b) is explicitly stated
3. Check for workaround availability (c) - absence = true
4. If a + b + c are all true → Assign P0
5. If not, check for (f + d) or (b + d) → Assign P1
6. If not, check for e (executive sender) or d (deadline) → Assign P2
7. Default to P3 if none apply

## Cautions
- Must strictly follow evaluation order (P0 > P1 > P2 > P3)
- Requires explicit confirmation of all facts from email body
- Executive sender (e) alone does not trigger P2 unless no higher conditions apply
- Urgent request (f) must be explicitly stated to trigger P1 or P2

Current observations and environment feedback always override this skill.