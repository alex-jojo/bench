# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six facts: service failure (a), customer impact (b), workaround availability (c), deadline (d), sender role (e), and urgency (f). The priority is determined by the first true condition in the ordered sequence (a, b, c). If none are true, default to P3.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P2.
3. If b is false, check if no workaround is available (c). If true, assign P0.
4. If none of a, b, c are true, default to P3.

## Retrieved Lessons
- **MX-mx10-h03**: If the customer's business is affected (b) and no workaround is available (c), prioritize P2. However, in this case, c is false, so b alone determines P2.
- **MX-mx10-h14**: If no workaround is available (c), prioritize P0. Here, c is false, so this lesson does not apply.
- **MX-mx10-h10**: Executive role (e) and urgent request (f) do not override the first true condition (a, b, or c). Since b is true, e and f are secondary.
- **MX-mx10-h04**: Service failure (a) takes precedence over other factors. Here, a is false, so b is the first true condition.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service is running normally → a is false.
2. **Check for customer impact (b)**: The customer's work is blocked → b is true.
3. **Check for no workaround (c)**: A workaround is available → c is false.
4. **Check for deadline (d)**: No deadline is mentioned → d is false.
5. **Check for executive role (e)**: Sender is an executive → e is true.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately." → f is true.
7. **Apply priority rules**: Since b is true and a/c are false, assign **P2**.

## Cautions
- Conditions are evaluated in strict order (a → b → c). External factors like deadlines (d), executive role (e), or urgency (f) do not override the first true condition.
- Ensure the email's content matches the facts. For example, if a workaround is explicitly stated, c is false.
- If the customer's business is affected (b) but no service failure (a) is reported, prioritize P2 unless a workaround is unavailable (c).
- Always verify the email's body for exact wording to avoid misinterpretation of facts.