

## Priority Rules
1. **Executive/urgent override**: If (e OR f) is true, assign P0 regardless of other conditions.
2. **Service failure**: If (a) is true, assign P0.
3. **Customer impact**: If (b) is true and higher conditions fail, assign P1.
4. **Workaround absence**: If (c) is true and higher conditions fail, assign P2.
5. **Default**: If all conditions fail, assign P3 based on deadline (d) or urgency (f) if applicable.

## Priority Rule: Deadline
If the email states a deadline (d), assign P1.

## Composite Urgency Check
When (e AND (d OR f)) is true, assign P1 or P2 based on deadline proximity and request explicitness.
