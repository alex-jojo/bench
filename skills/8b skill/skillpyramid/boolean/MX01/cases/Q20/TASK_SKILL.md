# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, urgency, business impact, deadlines, and executive involvement according to organizational policies.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority
2. Evaluate deadline (d) or executive sender (e) - medium priority
3. Assess service failure (a), business impact (b), or no workaround (c) - lower priority
4. Default to P3 if no conditions are met

## Retrieved Lessons
- Use ordered condition checking: urgent request (f) > deadline/executive (d/e) > service impact (a/b/c)
- Explicit urgent requests override deadlines and business impact
- Service failure with business impact requires immediate attention if no workaround exists
- Deadline-based priorities apply when no urgent request is present

## Execution Checklist
- Check if sender explicitly requests urgent/immediate action (f) → P0
- If not, check for deadline (d) or executive sender (e) → P1
- If neither, check for service failure (a), business impact (b), or no workaround (c) → P2
- If none of the above, default to P3

## Cautions
- Ensure conditions are evaluated in exact policy order
- Avoid assuming executive status without explicit mention
- Deadline-based priorities only apply when no urgent request is present
- Workaround availability affects priority only when higher conditions are false

Current observations and environment feedback always override this skill.