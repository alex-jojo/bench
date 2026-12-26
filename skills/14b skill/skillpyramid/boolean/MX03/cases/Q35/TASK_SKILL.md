# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on a hierarchical evaluation of service failures, business impact, deadlines, and sender urgency.

## Possible Strategies
Apply the three-tiered condition evaluation framework:
1. **P0**: Service failure (a) AND business impact (b)
2. **P1**: No workaround (c) AND deadline (d)
3. **P2**: Executive sender (e) OR explicit urgency request (f)
4. **Default P3**: If none of the above conditions are met

## Retrieved Lessons
- **priority-evaluation-framework** establishes strict evaluation order: P0 > P1 > P2 > P3
- **MX-mx03-h05** confirms deadline (d) and workaround status (c) are critical for P1
- **MX-mx03-h12** validates that service failure (a) + business impact (b) directly trigger P0 regardless of other factors

## Execution Checklist
1. Check if **service failure (a)** AND **business impact (b)** are both true:
   - If true, assign **P0** immediately
   - If false, proceed to next condition
2. Check if **no workaround (c)** AND **deadline (d)** are both true:
   - If true, assign **P1**
   - If false, proceed to next condition
3. Check if **executive sender (e)** OR **explicit urgency request (f)** is true:
   - If true, assign **P2**
   - If false, assign **P3**

## Cautions
- Always evaluate conditions in strict order (P0 → P1 → P2 → P3)
- A deadline (d) alone does not justify P1 without no-workaround (c)
- Executive status (e) or urgency request (f) only triggers P2 if higher conditions fail
- Service failure + business impact (a+b) always override other factors for P0

Current observations and environment feedback always override this skill.