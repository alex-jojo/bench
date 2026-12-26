# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating urgency, service impact, and sender role according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority (P0)
2. Evaluate executive sender (e) with deadline (d) - medium priority (P1)
3. Assess service failure (a), business impact (b), or no workaround (c) - moderate priority (P2)
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Condition-evaluation-priority: Use ordered condition checks (f > d/e > a/b/c)
- mx-mx01-h16: Apply P3 only when no workaround exists and no urgent conditions apply
- mx-mx01-h06: Enforce strict condition evaluation order without overrides

## Execution Checklist
1. **Check urgent request (f)**: "This is urgent. Please act immediately..." → **True**
   - Priority: P0 (highest)
2. **Verify executive sender (e) with deadline (d)**: Sender is executive but no deadline stated → **False**
3. **Assess service impact (a/b/c)**: Service failure (a) and no workaround (c) present → **True** (but overridden by f)
4. **Default to P3**: All conditions false → **False**

## Cautions
- Urgent request (f) overrides all other conditions
- Executive sender (e) requires paired deadline (d) for P1
- Service failure (a) and no workaround (c) are separate factors
- Always evaluate conditions in strict order (f > d/e > a/b/c)

Current observations and environment feedback always override this skill.