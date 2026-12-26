# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence.

## Possible Strategies
Evaluate three hierarchical conditions in order:
1. Service failure + business impact + no workaround (a AND b AND c)
2. Deadline + urgency request (d OR f)
3. Executive sender (e)
Default to P3 if none apply.

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Three-step condition hierarchy with executive/urgency modifiers.
- **priority-evaluation-hierarchy**: Hierarchical condition evaluation for priority determination.
- **MX-mx06-h15**: Keyword relevance to service failure, workaround availability, and urgency markers.

## Execution Checklist
1. **Check Condition 1**: If the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c) → Assign **P0**.
2. **Check Condition 2**: If the email states a deadline (d) or the sender explicitly asks for urgent action (f) → Assign **P2**.
3. **Check Condition 3**: If the sender is an executive (e) → Assign **P1**.
4. **Default**: If none of the above apply → Assign **P3**.

## Cautions
- Must strictly follow condition evaluation order.
- Sender role classification requires explicit executive title verification.
- Urgency request (f) is only valid if the sender explicitly asks for immediate action.
- Service failure (a) alone does not trigger P0 unless business impact (b) and no workaround (c) are also present.

Current observations and environment feedback always override this skill.