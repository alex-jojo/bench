# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, evaluate the priority based on this condition.
2. If a is false, check if (b AND c) OR d is true. If true, evaluate the priority based on this condition.
3. If the above are false, check if e OR f is true. If true, evaluate the priority based on this condition.
4. If none of the conditions apply, default to P3.

## Retrieved Lessons
- **MX-mx03-h09**: If a (service failure) is true and b (customer impact) is false, prioritize P2.
- **MX-mx03-h14**: If c (no workaround) is true, prioritize P2.
- **MX-mx03-h19**: If d (deadline) is true and e (executive) is true, prioritize P0.

## Execution Checklist
1. **Check for service failure (a)**: The email states "internal processing service has failed" → **a is true**.
2. **Check for customer impact (b)**: The customer's work is unaffected → **b is false**.
3. **Check for workaround availability (c)**: A workaround is available → **c is false**.
4. **Check for deadline (d)**: No agreed delivery date → **d is false**.
5. **Check sender role (e)**: Sender is a Project Specialist → **e is false**.
6. **Check for explicit urgency (f)**: "This is urgent. Please act immediately." → **f is true**.

**Decision Points**:
- **Condition 1 (a)** is true → Priority is determined by a.
- Since a is true, the priority is **P2** (as per MX-mx03-h09, where a is true and b is false).

## Cautions
- Ensure conditions are evaluated in strict order. Explicit urgency (f) only affects priority if a deadline is stated.
- If a service failure is confirmed (a is true) and the customer is unaffected (b is false), prioritize P2 regardless of other factors.
- If a deadline (d) is stated and a is true, d takes precedence over a.
- Always prioritize P0 if a deadline (d) is stated and the sender is an executive (e).