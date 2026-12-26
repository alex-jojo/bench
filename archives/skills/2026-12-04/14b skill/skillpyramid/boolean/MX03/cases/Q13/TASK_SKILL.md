# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) according to organizational policy rules that prioritize executive urgency, service failures, and deadlines.

## Possible Strategies
1. Check if the sender is an executive requesting urgent action (e AND f) → P0
2. If no workaround is available (c) → P0
3. If executive sender with no critical conditions (e AND ¬a AND ¬b AND ¬c) → P1
4. Default to P2 or P3 based on remaining conditions

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when sender is an executive and explicitly requests urgency (e AND f).
- **MX-mx03-h01**: Assign P1 to executive emails without service failure, business impact, or workaround issues unless overridden.
- **MX-mx03-h04**: Assign P0 when no workaround is available (c) or when executive urgency applies (e AND f).

## Execution Checklist
1. Verify sender is an executive (e) and explicitly requests urgency (f) → Assign P0
2. If not, check if no workaround is available (c) → Assign P0
3. If neither, check if sender is an executive (e) and a, b, c are all false → Assign P1
4. If none apply, evaluate remaining conditions for default priority (P2/P3)

## Cautions
- Executive urgency (e AND f) takes precedence over all other conditions.
- No workaround (c) alone triggers P0 regardless of urgency.
- Default priority applies only after all conditions are explicitly checked.
- Never assume urgency from deadlines or service failures unless explicitly stated.

Current observations and environment feedback always override this skill.