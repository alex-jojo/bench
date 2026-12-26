# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority according to organizational policies by evaluating service failures, business impact, deadlines, executive involvement, and urgent requests in sequential order.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority (P0)
2. If absent, evaluate deadline (d) or executive sender (e) - medium priority (P1)
3. If neither, assess service failure (a), business impact (b), or no workaround (c) - moderate priority (P2)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **condition-evaluation-priority**: Use ordered condition checking (f → d/e → a/b/c) for consistent policy enforcement
- **mx-mx01-h18**: Service failure (a) triggers evaluation but only affects priority if higher conditions (f/d/e) are absent
- **mx-mx01-h06**: Maintain strict condition evaluation order without policy overrides

## Execution Checklist
- **Check urgent request (f)**: "This is urgent. Please act immediately..." → **True**
- **Verify deadline (d) or executive (e)**: No deadline mentioned, sender is executive (e) → **False**
- **Confirm service failure (a), business impact (b), or no workaround (c)**: Service failure (a) and business impact (b) confirmed, workaround (c) available → **False**
- **Default to P3**: All conditions false → **False**

## Cautions
- Executive sender (e) only triggers P1 if urgent request (f) is false
- Workaround presence (c) only affects P2 calculation
- Always evaluate conditions in strict order (f → d/e → a/b/c)

Current observations and environment feedback always override this skill.