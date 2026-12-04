# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational rules involving service failures, business impact, deadlines, and sender urgency.

## Possible Strategies
1. Check for executive urgency (e AND f) → P0
2. Check for service/workaround issues (a OR c) → P2
3. Check for business impact with deadline (b AND d) → P1
4. Default to P3 if no conditions match

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when sender is executive (e) and explicitly requests urgent action (f)
- **MX-mx03-h07**: Prioritize P0 when e AND f, otherwise evaluate business impact (b) with deadline (d)
- **MX-mx03-h05**: Consider deadlines (d) and urgency (f), defer to P0 when e AND f

## Execution Checklist
1. Confirm sender is executive (e) and explicitly requests urgent action (f):
   - If true → Assign P0 immediately
   - If false → Proceed to next check

2. Check for service failure (a) OR no workaround (c):
   - If true → Assign P2
   - If false → Proceed to next check

3. Verify business impact (b) AND deadline (d):
   - If true → Assign P1
   - If false → Default to P3

## Cautions
- Must strictly follow condition evaluation order
- Deadline proximity alone doesn't override business impact unless combined with urgency
- Executive sender (e) without urgent request (f) does not trigger P0
- Workaround availability (¬c) affects priority evaluation

Current observations and environment feedback always override this skill.