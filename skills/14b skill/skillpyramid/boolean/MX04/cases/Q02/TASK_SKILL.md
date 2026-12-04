# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency, with higher conditions overriding lower ones.

## Possible Strategies
Evaluate conditions in the following order:
1. **P0**: Service failure (a) + business impact (b) + no workaround (c)
2. **P1**: Business impact (b) OR no workaround (c) OR deadline (d)
3. **P2**: Executive sender (e) OR urgent request (f)
4. **Default to P3**: If none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Combines service failure, deadlines, and urgency flags in priority hierarchy
- **email-priority-determination**: Uses hierarchical condition evaluation for priority assignment
- **MX-mx04-h13**: Recognizes urgent action requests as strong priority indicators, but only when no higher conditions are met

## Execution Checklist
1. **Check for P0**: Confirm if all of (a = service failure, b = business impact, c = no workaround) are true. If yes, assign **P0**.
2. **Check for P1**: If any of (b = business impact, c = no workaround, d = deadline) are true, assign **P1**.
3. **Check for P2**: If any of (e = executive sender, f = urgent request) are true, assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- **Strict Evaluation Order**: Always evaluate conditions in the specified order (P0 > P1 > P2 > P3). Higher conditions override lower ones.
- **Urgent Requests (f)**: While urgent requests (f) are strong indicators, they only trigger P2 if no higher conditions (P0/P1) are met.
- **Service Failure + Deadline**: A service failure (a) with a deadline (d) but no business impact (b) or urgent request (f) still qualifies for P1, not P0.
- **Executive Sender (e)**: The sender's role as an executive (e) only affects priority if no higher conditions are met.

Current observations and environment feedback always override this skill.