# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, deadlines, and urgent requests.

## Possible Strategies
Evaluate the email content against the following conditions in order:
1. **Service Failure (a) and Customer Impact (b)**: If both are true, assign **P0**.
2. **Executive Sender (e) or Urgent Request (f)**: If either is true, assign **P2**.
3. **Deadline (d)**: If true, assign **P1**.
4. **No Workaround (c)**: If true, assign **P2**.
5. Default to **P3** if none of the above conditions are met.

## Retrieved Lessons
- **mx-priority-check**: Prioritize service failures (a) and customer impact (b) over urgent requests (f) when both are true.
- **priority-assessment**: Urgent requests (f) and executive senders (e) trigger **P2** even if service failures (a) are present.
- **mx-email-priority-check**: Deadlines (d) and no workaround (c) are secondary conditions that may influence priority if higher-priority factors are absent.

## Execution Checklist
- **Check for Service Failure (a)**: "internal processing service has failed and has not yet recovered" → **True**
- **Check for Customer Impact (b)**: "customer has confirmed that their work is proceeding normally" → **False**
- **Check for Executive Sender (e)**: "sender is a Project Specialist" → **False**
- **Check for Urgent Request (f)**: "This is urgent. Please act immediately" → **True**
- **Check for Deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
- **Check for No Workaround (c)**: "There is currently no workaround available" → **True**

## Cautions
- **P0 takes precedence** over all other conditions if service failure (a) and customer impact (b) are both true.
- **Urgent requests (f)** and **executive senders (e)** trigger **P2** even if service failures (a) are present.
- **Deadline (d)** and **no workaround (c)** are secondary conditions that may influence priority if higher-priority factors are absent.
- **Default to P3** only if none of the conditions (a, b, c, d, e, f) are met.

Current observations and environment feedback always override this skill.