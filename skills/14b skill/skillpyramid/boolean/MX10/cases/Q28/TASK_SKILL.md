# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of six binary facts (a-f) according to organizational policy.

## Possible Strategies
Evaluate three ordered conditions:
1. Service failure + business impact + no workaround (a+b+c)
2. Deadline + executive sender + urgent request (d+e+f)
3. Default fallback (P3)

## Retrieved Lessons
- From Hierarchical-Email-Priority-Framework: Higher-priority conditions (a+b+c) override lower ones (d+e+f). 
- From MX-mx10-h09: When a, b, and f are false, default to P3.
- From MX-mx10-h20: "Follow usual schedule" indicates f is false even if deadlines exist.

## Execution Checklist
1. **Check Condition 1**:
   - If a (service failure) is true AND b (business impact) is true:
     - If c (no workaround) is true → Assign P0
     - If c is false → Assign P1
   - If a or b is false → Proceed to Condition 2

2. **Check Condition 2**:
   - If d (deadline) is true AND (e (executive) is true OR f (urgent request) is true) → Assign P1
   - If a is true AND (d OR e/f) is true → Assign P0
   - If d is true but e/f are false → Assign P2

3. **Default Rule**:
   - If all conditions are false → Assign P3

## Cautions
- "Follow usual schedule" explicitly negates f (urgent request) even with near deadlines
- P3 is reserved only when a, b, d, e, f are all false
- Workaround availability (c) only affects Condition 1 evaluation

Current observations and environment feedback always override this skill.