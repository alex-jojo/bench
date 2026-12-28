# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against six conditions in order of precedence: service failure (a), customer impact (b), no workaround (c), deadline (d), sender as executive (e), and urgent request (f). The first true condition determines the priority. If none are true, the default (d) is used.

## Retrieved Lessons
- **MX-mx12-h18**: Service failure (a) takes precedence over other conditions.
- **MX-mx12-h02**: Deadline (d) overrides other conditions if true.
- **MX-mx12-h11**: No workaround (c) maps to P1 if no higher-priority conditions are true.
- **MX-mx12-h05**: Executive status (e) and deadline (d) influence priority but are secondary to service failure (a).

## Execution Checklist
1. **Check for service failure (a)**: If true, assign **P0**.
2. **Check for customer impact (b)**: If true, assign **P1**.
3. **Check for no workaround (c)**: If true, assign **P2**.
4. **Check for deadline (d)**: If true, assign **P0** (overrides previous conditions).
5. **Check for sender as executive (e)**: If true, assign **P0** (overrides previous conditions).
6. **Check for urgent request (f)**: If true, assign **P0** (overrides previous conditions).
7. **Default (d)**: If none of the above are true, assign **P3**.

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).
- Deadline (d) and executive (e) factors may override lower-priority conditions if applicable.
- Ensure conditions are evaluated in the correct sequence to avoid misclassification.
- The default (d) is used only if none of the first three conditions (a, b, c) are true.