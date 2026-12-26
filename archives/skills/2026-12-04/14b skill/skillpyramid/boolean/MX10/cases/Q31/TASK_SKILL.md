# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical condition checks: service failure + business impact > deadline + executive/urgent request > default P3.

## Possible Strategies
1. Check for service failure (a) and business impact (b) with no workaround (c) → P0
2. If a/b false, check for deadline (d) with executive sender (e) or urgent request (f) → P1
3. If d true but e/f false → P2
4. If all conditions false → P3

## Retrieved Lessons
- From Hierarchical-Email-Priority-Framework: Ordered condition hierarchy (a+b+c > d+e+f > P3) with explicit priority mappings
- From MX-mx10-h20: Deadline detection (d) requires explicit time reference, sender role verification
- From MX-mx10-h01: Service status (a) and workaround availability (c) checks must precede other conditions

## Execution Checklist
1. **Check service status** (a): Is the service failing? (False in this case)
2. **Check business impact** (b): Is customer work blocked? (True)
3. **Check workaround availability** (c): Is a workaround available? (True)
4. **Check deadline** (d): Is a specific deadline stated? (True - 09:00 on November 10)
5. **Check sender role** (e): Is sender an executive? (False - Project Specialist)
6. **Check urgency request** (f): Is urgent action explicitly requested? (False - "follow usual schedule")

## Cautions
- Strictly follow evaluation order: a+b+c > d+e+f > P3
- Deadline (d) requires explicit time reference (not just "soon")
- Executive status (e) must be explicitly confirmed (not just "specialist")
- Urgent request (f) must be explicitly worded ("urgent", "immediate", etc.)

Current observations and environment feedback always override this skill.