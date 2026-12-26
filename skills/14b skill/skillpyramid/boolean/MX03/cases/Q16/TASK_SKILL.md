# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a three-tiered condition evaluation framework.

## Possible Strategies
1. Check for service failure + business impact (P0)
2. Check for no workaround + deadline (P1)
3. Check for executive sender or urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- The priority-evaluation-framework establishes the core condition hierarchy: service failure + business impact > no workaround + deadline > executive/urgent request.
- MX-mx03-h07 clarifies that urgency requests (f) alone do not override default P3 when service failure (a) is false and sender is non-executive (e) is false.
- MX-mx03-h12 confirms executive urgency (e + f) overrides other factors to trigger P0, but this case lacks executive sender (e = false).

## Execution Checklist
1. [Check a] Is there a service failure? (False - service is normal)
2. [Check b] Is customer business affected? (True - work blocked)
3. [Check c] Is no workaround available? (False - workaround exists)
4. [Check d] Is there a stated deadline? (False - no delivery date agreed)
5. [Check e] Is sender an executive? (False - Project Specialist)
6. [Check f] Is there explicit urgency request? (True - "act immediately")
7. Apply condition order:
   - (a AND b) → P0? (False)
   - (c AND d) → P1? (False)
   - (e OR f) → P2? (True)
   - Default → P3? (No)

## Cautions
- Strictly follow evaluation order: P0 > P1 > P2 > P3
- A deadline (d) alone does not trigger P1 without no workaround (c)
- Executive sender (e) or urgency (f) only triggers P2 when Conditions 1-2 are false
- This case demonstrates that urgency (f) without service failure (a) or executive sender (e) results in P2, not P0

Current observations and environment feedback always override this skill.