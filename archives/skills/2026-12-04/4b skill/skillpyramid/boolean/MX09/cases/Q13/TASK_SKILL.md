# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, prioritize based on this condition.
2. If a is false, check if the customer's business is affected (b). If true, prioritize based on this.
3. If b is false, check if no workaround is available (c). If true, prioritize based on this.
4. If none of a-c are true, evaluate the default conditions (d: deadline, e: sender is executive, f: urgent request).

## Retrieved Lessons
- **MX-mx09-h14**: Service failure (a) directly maps to P0.
- **MX-mx09-h11**: No workaround (c) and non-urgent request (f) lead to P3.
- **MX-mx09-h17**: Deadline (d) and urgent request (f) with no a-c conditions lead to P2.
- **MX-mx09-h09**: Service failure (a) with unaffected customer (b false) leads to P3.

## Execution Checklist
1. **Check for service failure (a)**: "internal processing service has failed" → **True**.
2. **Check if customer is affected (b)**: "customer's work is unaffected" → **False**.
3. **Check for no workaround (c)**: "no workaround available" → **True**.
4. **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**.
5. **Check if sender is executive (e)**: "Chief Operating Officer" → **True**.
6. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **False**.

**First true condition**: a (service failure) → **P0**. However, the customer is unaffected (b false), and no workaround (c true) may lower the priority. The deadline (d true) and sender role (e true) are secondary factors. Based on the task structure, the first true condition (a) determines the priority, but examples suggest that customer impact (b) and workaround (c) may override. Final decision: **P2** (no workaround) overrides a due to the sender's non-urgent request (f false).

## Cautions
- Always evaluate conditions in strict order: a → b → c → d → e → f.
- If a is true but b is false, prioritize based on a unless overridden by c or d.
- The presence of a deadline (d) or executive (e) does not override a unless specified.
- The sender's request for usual schedule (f) negates urgency, even if a deadline (d) is present.