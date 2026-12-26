

## Priority Evaluation Rules
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3
2. Condition 1 (P0): If (a AND b) OR (e AND f) OR (f AND a) OR (f AND b)
3. Condition 2 (P1): If (c AND d) OR (f AND d) OR (e AND d)
4. Condition 3 (P2): If (b AND d) OR (e AND c)
5. Default to P3 only when all conditions are false

## Fact Interpretation Guidelines
- **Service failure (a)**: Any mention of system/service malfunction.
- **Deadline (d)**: Any explicit date/time for completion, even if distant.
- **Workaround (c)**: Presence of any alternative solution.
- **Executive sender (e)**: Roles like 'Chief', 'Director', or 'VP' in the sender's title.
- **Urgent request (f)**: Explicit requests for 'immediate action' or 'urgent' in the email body.

## Urgency Flag Interpretation
- f is true only if the sender explicitly requests urgent/immediate action and does NOT ask to follow the usual schedule
- A deadline (d) alone does not trigger f
- 'Follow usual schedule' explicitly negates f even with near deadlines

## Executive Sender Priority
- e (executive sender) requires special attention:
  * If e is true and combined with a, b, or f, prioritize P0/P1 over default P3
  * e with d should trigger P1 unless overridden by higher conditions
  * e's presence is equivalent to f being true unless explicitly stated to follow usual procedures
