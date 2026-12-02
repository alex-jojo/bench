

## Priority Decision Framework

1. **P0 Priority**: Assign when (e AND f) - Executive sender with explicit urgent request overrides all other factors.

2. **P1 Priority**: Assign when (d AND c AND f) - Deadline exists, workaround available, and urgency requested.

3. **P2 Priority**: Assign when (a AND b AND c AND d AND ¬f) - Service failure impacting business with no workaround, deadline present, and no urgency request.

4. **Executive Default Rule**: When (e AND ¬f), evaluate:
   - If (a AND c) → P2
   - Else → P1

5. **Default P3**: Apply when none of the above conditions are met.

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: check Condition 1 first, then Condition 2, then Condition 3. Use the first true condition to determine priority. Only apply the default if all three conditions are false.

## Urgency Fact Priority
If the sender is an executive (e) and explicitly requests urgent action (f), prioritize this combination as P0. If the sender is an executive but does not request urgency (f is false), use the default unless other conditions apply.

## Urgency Fact Clarification
- **f (urgency request)** is only true if sender explicitly asks for urgent/immediate action
- A request to follow usual schedule makes f=false even with near deadlines

## Deadline and Workaround Logic
A stated deadline (d) alone does not guarantee P0. Combine with service failure (a) and business impact (b) for higher priority. No workaround (c) increases urgency but must be evaluated with other factors.

## Deadline Fact Clarification
- **d (deadline)** is true for any stated deadline, regardless of proximity
- d alone does not imply urgency (f) unless explicitly requested
