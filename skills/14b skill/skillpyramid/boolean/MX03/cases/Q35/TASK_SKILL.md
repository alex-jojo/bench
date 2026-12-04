# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational rules that prioritize executive urgency, service failures with no workaround, and deadlines with business impact.

## Possible Strategies
Evaluate conditions in this order:
1. Check if sender is executive (e) and explicitly requests urgent action (f) → assign P0
2. Check if service failure (a) and no workaround (c) → assign P1
3. Check if deadline (d) and business impact (b) → assign P1
4. Default to P3 if none apply

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when sender is executive (e) and requests urgent action (f)
- **MX-mx03-h07**: Executive urgency (e and f) overrides all other conditions
- **MX-mx03-h04**: P0 when no workaround (c) or executive urgency (e and f)
- **MX-mx03-h01**: Executive sender with non-urgent conditions gets P1

## Execution Checklist
1. Confirm sender is executive (e) and explicitly requests urgent action (f) → assign P0 immediately
2. If not, check if service failure (a) and no workaround (c) → assign P1
3. If not, check if deadline (d) and business impact (b) → assign P1
4. If none apply, assign default P3

## Cautions
- Executive urgency (e and f) takes precedence over all other conditions
- Do not evaluate lower-priority conditions if higher-priority ones are met
- A stated deadline (d) alone does not justify P0 unless paired with e and f

Current observations and environment feedback always override this skill.