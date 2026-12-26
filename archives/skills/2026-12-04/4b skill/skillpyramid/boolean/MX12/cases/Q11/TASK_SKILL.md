# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. Default to P3 if none of the above apply

## Retrieved Lessons
- **MX-mx12-h04**: No workaround (c = true) → P2, but in this case c = false.
- **MX-mx12-h11**: Conditions evaluated in strict order.
- **MX-mx12-h13**: Executive urgency (e = true) or urgent request (f = true) with service failure (a = true) → P2, but a = true overrides this.

## Execution Checklist
1. **Check service failure (a)**: The email reports a service failure (internal processing service failed) → **a = true**.
2. **Check customer impact (b)**: Customer's work is unaffected → **b = false**.
3. **Check no workaround (c)**: Workaround is available → **c = false**.
4. **Check deadline (d)**: No deadline specified → **d = false**.
5. **Check sender is executive (e)**: Sender is a Project Specialist → **e = false**.
6. **Check urgent request (f)**: Sender says "This is urgent" → **f = true**.

**First true condition**: a = true → **Priority: P0**.

## Cautions
- Conditions must be evaluated in strict order. Service failure (a) takes precedence over other conditions.
- Environment feedback always overrides logic. If the email explicitly states a deadline or customer impact, adjust accordingly.
- Workaround availability (c) only affects priority if a = false and b = true.