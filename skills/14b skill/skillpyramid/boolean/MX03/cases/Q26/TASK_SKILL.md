# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-tiered condition evaluation framework aligned with organizational policy.

## Possible Strategies
Apply hierarchical condition checks in this order:
1. Service failure + business impact → P0
2. No workaround + deadline → P1
3. Executive sender or urgent request → P2
Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-framework** provides the core condition hierarchy with strict evaluation order
- **MX-mx03-h20** emphasizes that urgent requests (f) can trigger P2 even without executive status
- **MX-mx03-h05** clarifies that no workaround (c) or deadline (d) alone can trigger P1
- **MX-mx03-h12** shows executive urgency (e+f) can override other factors for P0

## Execution Checklist
1. Check for service failure (a) AND business impact (b)
   - If true → Assign **P0**
2. If not, check for no workaround (c) AND deadline (d)
   - If true → Assign **P1**
3. If not, check for executive sender (e) OR urgent request (f)
   - If true → Assign **P2**
4. If all above false → Assign **P3**

## Cautions
- Strictly follow evaluation order: P0 overrides P1/P2, P1 overrides P2
- Deadline proximity alone doesn't trigger P1 without no-workaround (c)
- Executive status (e) is required for P0/P1, not just role title
- Urgent request (f) alone triggers P2 only when Conditions 1-2 are false

Current observations and environment feedback always override this skill.