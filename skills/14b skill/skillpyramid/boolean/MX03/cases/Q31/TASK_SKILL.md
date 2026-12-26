# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) based on a hierarchical evaluation of conditions related to service failures, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order:
1. Check for service failure (a) AND business impact (b) → P0
2. Check for no workaround (c) AND deadline (d) → P1
3. Check for executive sender (e) OR urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-framework**: Confirms the three-tiered condition evaluation order where P0 overrides P1/P2, and P1 overrides P2.
- **MX-mx03-h05**: Clarifies that condition 2 (P1) requires both no workaround (c) and deadline (d), not either/or.
- **MX-mx03-h12**: Highlights that executive sender (e) or urgent request (f) can override lower conditions but only if true.

## Execution Checklist
1. **Check Condition 1 (P0)**: Is service failure (a) true AND business impact (b) true?
   - In this case: a = false (service normal), b = true → Condition 1 fails
2. **Check Condition 2 (P1)**: Is no workaround (c) true AND deadline (d) true?
   - In this case: c = false (workaround exists), d = true → Condition 2 fails
3. **Check Condition 3 (P2)**: Is sender executive (e) true OR urgent request (f) true?
   - In this case: e = false (Project Specialist), f = false (usual schedule requested) → Condition 3 fails
4. **Default to P3**: All conditions failed → Assign P3

## Cautions
- Strictly follow condition evaluation order (P0 → P1 → P2 → P3). Later conditions cannot override earlier ones.
- A deadline (d) alone does not trigger P1 unless paired with no workaround (c).
- Executive sender (e) or urgent request (f) only triggers P2 if Conditions 1 and 2 are false.
- The presence of a deadline (d) with available workaround (c) does not elevate priority beyond P3 unless paired with other conditions.

Current observations and environment feedback always override this skill.