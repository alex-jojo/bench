# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of service failures, business impact, and urgency markers.

## Possible Strategies
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline + executive sender + urgent request (P1)
3. Check for executive sender + urgent request (P2)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Condition hierarchy (a+b+c > d+e+f > default P3)
- **MX-mx10-h20**: Urgency markers like "act immediately" map to f=true

## Execution Checklist
1. **Identify service failure (a)**: Check for explicit service failure statements
2. **Check business impact (b)**: Confirm customer work is blocked
3. **Verify no workaround (c)**: Ensure no alternative solutions exist
4. **If a+b+c are true**: Assign P0 immediately
5. **If a+b+c false**: Check for deadline (d), executive sender (e), and urgent request (f)
6. **If d+e or d+f are true**: Assign P1
7. **If e+f are true without d**: Assign P2
8. **If all conditions false**: Assign P3

## Cautions
- Ensure all six facts are uniquely assigned across conditions
- Avoid assuming deadline presence when not explicitly stated
- "Urgent request" (f) alone does not trigger P0/P1 unless paired with a or d
- Executive sender (e) must be explicitly confirmed

Current observations and environment feedback always override this skill.