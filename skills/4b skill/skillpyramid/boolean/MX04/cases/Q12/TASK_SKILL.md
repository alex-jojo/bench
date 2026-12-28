# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order.
2. The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx04-h07**: No workaround (c) alone triggers P0 if no higher conditions are met.
- **MX-mx04-h12**: No workaround (c) overrides urgency (f) and deadline (d) when service failure (a) is false.
- **MX-mx04-h19**: Executive sender (e) and urgency (f) do not override no-workaround (c) when service failure (a) is false.
- **MX-mx04-h02**: Service failure (a) always takes precedence over other conditions.

## Execution Checklist
1. **Check for service failure (a)**: "Internal processing service has failed" → **True**.
2. **Check for customer impact (b)**: "Customer's work is proceeding normally" → **False**.
3. **Check for no workaround (c)**: "No workaround available" → **True**.
4. **Check for deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **True**.
5. **Check for executive sender (e)**: "Chief Operating Officer" → **True**.
6. **Check for urgent request (f)**: "This is urgent. Please act immediately" → **True**.

**First true condition is a (service failure)** → **P0**.

## Cautions
- Always evaluate conditions in order: a → b → c → d → e → f.
- Service failure (a) takes precedence over other conditions.
- Default to P3 only when none of the conditions are true.
- Executive sender (e) and urgency (f) do not override service failure (a) or no-workaround (c) when applicable.