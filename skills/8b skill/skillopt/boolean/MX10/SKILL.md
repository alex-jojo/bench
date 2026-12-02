

## Condition Evaluation Rules
1. Evaluate conditions in strict priority order: (a OR b) > (c OR d) > (e OR f)
2. Use negated facts explicitly: 'no workaround' = fact c, 'workaround available' = ¬c
3. Apply first true condition; default to P3 if all false

## Fact Recognition Guidelines
- 'No workaround' = fact c
- 'Workaround available' = ¬c
- 'Deadline stated' = fact d
- 'Executive sender' = fact e
- 'Urgent request' = fact f

## Priority Logic
1. **Service Failure (a)**: If the email reports a service failure, assign P0.
2. **Customer Impact + Deadline (b AND d)**: If the customer's business is affected and a deadline exists, assign P1.
3. **Executive Urgency (e OR f)**: If the sender is an executive or explicitly requests urgent action, assign P2.
4. **Default**: If none of the above, assign P3.

When a deadline (d) is stated but accompanied by request to follow usual schedule (f false), treat as non-urgent.
