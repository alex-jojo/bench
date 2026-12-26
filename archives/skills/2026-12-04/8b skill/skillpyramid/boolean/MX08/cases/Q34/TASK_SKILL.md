# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking conditions in order, with the first true condition determining the priority level.

## Possible Strategies
1. Check if **a (service failure)** is true → P0
2. If not, check if **b (customer impact) AND c (no workaround)** → P1
3. If not, check if **d (deadline) OR e (executive) OR f (urgent request)** → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **evaluate-priority-conditions**: Service failure (a) always takes precedence over other conditions for P0.
- **mx08-h01**: Executive status (e) only influences priority when earlier conditions (a/b/c/d) are false.
- **mx08-h09**: Urgent requests (f) are secondary to service failures (a) and customer impact (b).

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed and has not yet recovered" → **True**
- **Check for customer impact (b) AND no workaround (c)**: "customer has confirmed that their work is blocked" and "no workaround available" → **True** (but a is already true)
- **Check for deadline (d), executive (e), or urgent request (f)**: No deadline stated, sender is executive (e), but request is to follow usual schedule (f is false) → **False**
- **Default to P3**: All conditions false → **False**

## Cautions
- Conditions must be evaluated in strict order; executive status (e) alone does not override other conditions.
- If service failure (a) is true, priority is automatically P0 regardless of other factors.

Current observations and environment feedback always override this skill.