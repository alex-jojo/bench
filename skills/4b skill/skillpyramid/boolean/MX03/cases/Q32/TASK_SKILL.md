# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, executive sender, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a = true). If so, assign P0.
2. If not, check if the customer's business is affected (b = true) and no workaround is available (c = true). If so, assign P1.
3. If not, check if a deadline (d = true), executive sender (e = true), or urgent request (f = true) is present. If so, assign P0.
4. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx03-h01**: Executive role (e = true) overrides other factors if no other conditions are met, but deadlines (d) or urgent requests (f) take precedence.
- **MX-mx03-h04**: No workaround (c = true) maps to P1 when customer impact (b = false) is absent.
- **MX-mx03-h16**: Service failure (a = true) directly triggers P0, even if customer impact (b = false) or workaround (c = false) is present.
- **MX-mx03-h20**: Deadline (d = true) and urgent request (f = true) together with service failure (a = true) confirm P0.

## Execution Checklist
1. **Check service failure (a):** Is the email reporting a service failure?  
   - If **yes**, assign **P0**.
   - If **no**, proceed to next step.

2. **Check customer impact (b) and no workaround (c):** Is the customer's business affected (b = true) and is no workaround available (c = true)?  
   - If **yes**, assign **P1**.
   - If **no**, proceed to next step.

3. **Check deadline (d), executive (e), or urgent request (f):** Is there a deadline (d = true), is the sender an executive (e = true), or is there an urgent request (f = true)?  
   - If **yes**, assign **P0**.
   - If **no**, assign **P3**.

## Cautions
- Ambiguities in condition ordering may affect priority determination; always verify environment feedback.
- If a deadline (d) or urgent request (f) is present, they take precedence over customer impact (b) or workaround (c) in determining priority.
- The executive's role (e) is only relevant if no other conditions (a, b, c, d) are met.