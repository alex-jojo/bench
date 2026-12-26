# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of conditions: service failure + business impact + no workaround (a+b+c), deadline + urgency (d+f), executive sender (e), and default to P3.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if service failure + business impact + no workaround (a+b+c)
2. Check if deadline + explicit urgency (d+f)
3. Check if sender is executive (e)
4. Default to P3 if none match

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Defines condition hierarchy (executive override > urgency > critical failure > deadline > workaround > default).
- **MX-mx01-h03**: Confirms P0 when urgency (f) and deadline (d) are paired with business impact (b).
- **MX-mx01-h04**: Emphasizes that deadlines (d) alone do not justify higher than P3 without urgency (f) or executive sender (e).

## Execution Checklist
1. **Check for a+b+c**: If service failure (a), business impact (b), and no workaround (c) are all true, assign **P0**.
2. **Check for d+f**: If deadline (d) and urgent request (f) are true, assign **P0**.
3. **Check for e**: If sender is an executive (e), assign **P0**.
4. **Default**: If none of the above apply, assign **P3**.

## Cautions
- Ensure all six facts (a-f) are uniquely allocated across conditions.
- Avoid assuming executive status (e) unless explicitly stated.
- Respect strict evaluation order: higher-priority conditions (e.g., a+b+c) override lower ones (e.g., d+f).
- Do not assume urgency (f) from deadlines (d) alone.

Current observations and environment feedback always override this skill.