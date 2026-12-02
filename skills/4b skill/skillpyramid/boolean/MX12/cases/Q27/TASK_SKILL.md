# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a = true) → P0
2. Check if customer affected (b = true) and no workaround (c = true) → P0
3. Check if deadline (d = true), executive (e = true), and urgent (f = true) → P0
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **MX-mx12-h04**: No workaround (c = true) → P2, but only if service failure (a) is not true.
- **MX-mx12-h11**: Service failure (a = true) → P0.
- **MX-mx12-h09**: No workaround (c = true) → P2, but only if service failure (a) is not true.
- **MX-mx12-h19**: Deadline (d = true) → P0, but only if service failure (a) is not true.

## Execution Checklist
- **Check service failure (a)**: The email reports a service failure → **true**.
- **Check customer impact (b)**: Customer's business is affected → **true**.
- **Check no workaround (c)**: No workaround available → **true**.
- **Check deadline (d)**: Deadline specified → **true**.
- **Check executive sender (e)**: Sender is an executive → **true**.
- **Check urgent request (f)**: Sender explicitly asks for urgent action → **false** (they requested to follow the usual schedule).

**Decision Path**:
1. **a = true** → P0 (service failure).
2. **b = true and c = true** → P0 (customer impact + no workaround).
3. **d = true, e = true, f = false** → P0 (deadline + executive sender, but f is false).
4. **Default to P3** if none of the above apply.

**Final Priority**: P0

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadline (d) and executive (e) must both be true for condition 3.
- Urgent request (f) alone does not override other conditions.
- Default applies only when all conditions are false.
- Always verify that the email explicitly states the facts (e.g., "no workaround available" must be directly mentioned).