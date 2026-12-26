# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency, with higher conditions overriding lower ones.

## Possible Strategies
Evaluate three ordered conditions in sequence:
1. **P0**: Service failure (a) + no workaround (c) + deadline (d)
2. **P1**: Executive sender (e) + urgent request (f)
3. **P2**: Business impact (b)

If none of the conditions are met, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Combines service failure, deadlines, and sender urgency in a strict hierarchy.
- **email-priority-determination**: Uses ordered condition checks for priority assignment.
- **MX-mx04-h13**: Prioritizes immediate action requests from executives, but only when higher conditions are not met.

## Execution Checklist
1. **Check for P0**: Confirm the email reports a service failure (a), no workaround is available (c), and a deadline is stated (d). If all three are true, assign **P0**.
2. **Check for P1**: If the sender is an executive (e) and explicitly requests urgent action (f), assign **P1**.
3. **Check for P2**: If the customer's business is affected (b), assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- Conditions must be evaluated in strict sequence (P0 > P1 > P2 > P3).
- Higher-priority conditions (P0/P1) override lower ones (P2/P3).
- The presence of a deadline (d) alone does not justify higher priority without additional factors like service failure (a) or business impact (b).

Current observations and environment feedback always override this skill.