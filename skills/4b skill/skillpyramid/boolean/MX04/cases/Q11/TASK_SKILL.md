# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), and the default (deadline, executive, urgent request) in order. The first true condition determines the priority.

## Retrieved Lessons
- **a (service failure)**: If true, priority is P0 (MX-mx04-h02).
- **b (customer impact)**: If true, priority is P1 (MX-mx04-h10).
- **c (no workaround)**: If true, priority is P2 (MX-mx04-h07).
- **Default (d, e, f)**: If none of a-c are true, priority defaults to P3 (MX-mx04-h17).

## Execution Checklist
1. **Check for service failure (a)**: "Internal processing service has failed" → **True**.
2. **Check for customer impact (b)**: "Customer's work is unaffected" → **False**.
3. **Check for no workaround (c)**: "Workaround is available" → **False**.
4. **Default (d, e, f)**: No deadline (d), sender is not executive (e), urgent request (f) is true → **False**.

Since **a** is true, the priority is **P0**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → default).
- Urgent requests (f) do not override service failure (a) if a is true.
- Ensure the email's content is accurately parsed to avoid misclassifying facts.