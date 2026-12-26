# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Evaluate three ordered conditions:
1. **P0 Check**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **P1 Check**: If not, check if either (business impact and no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **P2 Check**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **P3 Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Confirms the strict hierarchy of P0 > P1 > P2 > P3.
- **priority-evaluation-framework**: Clarifies that conditions must be evaluated in sequence, with higher priorities taking precedence.
- **MX-mx01-h13**: Highlights that even with a, b, c, and f, the priority might default to P3 if the conditions do not explicitly prioritize a AND b AND c as P0. However, in this case, the presence of a, b, and c explicitly triggers P0.

## Execution Checklist
1. **Check for P0**: Confirm if the email reports a service failure (a), the customer's business is affected (b), and no workaround is available (c). If all three are true, assign **P0**.
2. **Check for P1**: If P0 is not met, check if either (b AND c) or a deadline (d) is present. If true, assign **P1**.
3. **Check for P2**: If P1 is not met, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- Ensure conditions are evaluated in strict order (P0 > P1 > P2 > P3).
- A deadline (d) only triggers P1 if the first two conditions are false.
- Executive sender (e) only triggers P2 if the first two conditions are false.
- The presence of a deadline (d) or urgent request (f) does not override the P0 condition if a, b, and c are all true.

Current observations and environment feedback always override this skill.