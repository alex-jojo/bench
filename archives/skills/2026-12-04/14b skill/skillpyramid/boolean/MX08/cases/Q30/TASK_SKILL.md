# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating conditions involving service failures, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate three ordered conditions with sub-rules:
1. **P0 Condition**: If service failure (a), business impact (b), and no workaround (c) are all true, assign P0 immediately.
2. **P1/P2 Conditions**: If deadline (d) and executive sender (e) are true, assign P1. If deadline (d) or urgent request (f) is true without higher-priority conditions, assign P1 or P2 based on business impact/workaround status.
3. **Default to P3**: If none of the above conditions apply.

## Retrieved Lessons
- **email-priority-evaluation-framework**: Hierarchical condition evaluation with P0 overriding all other factors.
- **MX-mx08-h20**: When a (service failure), b (business impact), and c (no workaround) are all true, assign P0 regardless of deadlines or sender role.
- **email-priority-evaluation-abstract-pattern**: Sequential rule matching with P0 taking precedence over all other conditions.

## Execution Checklist
1. **Check Condition a (service failure)**: Look for explicit confirmation of service failure in the email body.
2. **Check Condition b (business impact)**: Verify if the customer's work is blocked or affected.
3. **Check Condition c (no workaround)**: Confirm there is no available workaround.
4. **If a, b, and c are all true**: Assign **P0** immediately. This overrides all other conditions.
5. **If a, b, or c are false**: Check if deadline (d) and executive sender (e) are both true → assign **P1**.
6. **If only deadline (d) or urgent request (f) is true**: Assign **P1** or **P2** based on presence of business impact (b) or workaround status (c).
7. **If none of the above apply**: Assign **P3** as the default.

## Cautions
- Always evaluate conditions in the specified order (a → b → c → d → e → f).
- P0 takes precedence over all other conditions.
- P3 is only used when no higher conditions are met.
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0.
- Ensure all six facts (a-f) are uniquely allocated across conditions.

Current observations and environment feedback always override this skill.