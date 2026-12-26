# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, customer impact, and urgency indicators.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for service failure + customer impact + no workaround (P0)
2. Check for deadline, executive sender, or urgent request (P1)
3. Default to P3 if no conditions match

## Retrieved Lessons
- When a, b, and c are all true, assign P0 (MX-mx04-h06)
- When d, e, or f are true (in any combination), assign P1 (mx-priority-evaluation-framework)
- Default to P3 only when all conditions are false (MX-mx04-h05)

## Execution Checklist
1. **Check Condition 1** (a AND b AND c):
   - Is there a service failure? (a) → False (service is normal)
   - Is customer business affected? (b) → True (work is blocked)
   - Is no workaround available? (c) → False (workaround exists)
   - ❌ Condition 1 not met

2. **Check Condition 2** (d OR e OR f):
   - Is there a deadline? (d) → False (no delivery date agreed)
   - Is sender an executive? (e) → False (Project Specialist)
   - Is urgent action requested? (f) → True ("This is urgent. Please act immediately")
   - ✅ Condition 2 met → Assign P1

3. **Default** (if needed):
   - Only apply if both Condition 1 and 2 are false

## Cautions
- Conditions must be evaluated in strict order
- Lower priority conditions cannot override higher priority conditions
- Default P3 only applies when all conditions are false
- "Urgent" requests from non-executives still trigger P1 if no higher conditions are met

Current observations and environment feedback always override this skill.