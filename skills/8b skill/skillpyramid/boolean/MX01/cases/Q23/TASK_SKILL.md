# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, urgency, deadlines, and sender role according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority (P0)
2. If none, evaluate deadline (d) or executive sender (e) - medium priority (P1)
3. If neither, assess service failure (a), business impact (b), or no workaround (c) - moderate priority (P2)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use condition-evaluation-priority framework for ordered condition checking
- Prioritize urgent requests (f) over all other conditions
- Executive senders (e) only trigger if role explicitly indicates executive authority
- Deadline (d) is secondary to urgent request (f)

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "This is urgent. Please act immediately" → ✅ True
- Verify deadline existence (d) or executive sender (e): Deadline present but f already true → ❌ Not applicable
- Assess service failure (a), business impact (b), or no workaround (c): All true but overridden by f → ❌ Not applicable
- Default to P3 only if all conditions false: Not applicable here → ❌ Not applicable

## Cautions
- Strictly follow condition evaluation order: f > d/e > a/b/c
- Executive status (e) requires explicit "executive" role designation
- Deadline (d) only affects priority if no urgent request (f) is present
- Business impact (b) and no workaround (c) are secondary to urgent requests

Current observations and environment feedback always override this skill.