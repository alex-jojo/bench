# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical condition evaluation framework with service failure, business impact, and executive/urgency modifiers.

## Possible Strategies
1. Check for service failure (a) and business impact (b) to trigger P0
2. Evaluate workaround availability (c) and deadline (d) for P1
3. Consider deadline (d) or urgency request (f) for P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Three-step condition hierarchy with executive/urgency modifiers. Conditions must be evaluated in strict sequence.
- **priority-assignment-framework**: Executive sender (e) and urgency (f) modify but do not override primary condition hierarchy.
- **MX-mx06-h15**: Priority P1 is assigned when customer work is blocked (b) and no workaround is available (c).

## Execution Checklist
1. **Check for P0**: 
   - Confirm if (a = service failure) AND (b = business affected) are both true
   - Current email: a = false (service running normally), b = true (work blocked)
   - ❌ Condition fails (a is false)

2. **Check for P1**:
   - Confirm if (c = no workaround) AND (d = deadline stated)
   - Current email: c = false (workaround available), d = false (no deadline)
   - ❌ Condition fails (both false)

3. **Check for P2**:
   - Confirm if (d = deadline) OR (f = urgent request)
   - Current email: d = false, f = false (usual schedule requested)
   - ❌ Condition fails (both false)

4. **Default to P3**:
   - Apply default priority when all conditions fail
   - ✅ All conditions false, default to P3

## Cautions
- Executive sender (e) does not override condition hierarchy unless combined with urgency (f)
- Urgency request (f) must be explicit, "usual schedule" does not qualify
- Workaround availability (c) must be explicitly confirmed
- Default P3 applies only when no conditions are met

Current observations and environment feedback always override this skill.