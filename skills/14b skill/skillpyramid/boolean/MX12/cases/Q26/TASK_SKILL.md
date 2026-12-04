# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical condition evaluation framework based on service status, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions sequentially:
1. Check for service failure (a), business impact (b), and no workaround (c) → P0
2. Check for deadline (d) and executive sender (e) → P1
3. Check for executive sender (e) and urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- mx-email-priority-framework: Conditions must be evaluated in strict sequence (P0 > P1 > P2 > P3)
- MX-mx12-h06: Urgency markers like "immediately" and "urgent" trigger higher priority when combined with service failures
- mx-email-priority-hierarchy: Explicit urgency requests (f) only elevate priority when paired with executive senders (e)

## Execution Checklist
1. Verify if service failure (a), business impact (b), and no workaround (c) are all true → Assign P0
2. If not, check if deadline (d) is stated and sender is executive (e) → Assign P1
3. If not, check if sender is executive (e) and explicitly requests urgent action (f) → Assign P2
4. If none apply, default to P3

## Cautions
- Default to P3 if all conditions are false
- Urgency requests (f) alone do not justify higher priority without executive status (e)
- Avoid assuming urgency from non-executive senders without explicit markers
- A workaround (¬c) reduces urgency even with business impact (b) or urgency requests (f)

Current observations and environment feedback always override this skill.