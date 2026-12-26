# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and other factors defined by organizational policy.

## Possible Strategies
Evaluate the email against the three priority conditions (a, b, c) in order. If a condition is met, assign the corresponding priority. If none are met, use the default priority.

## Retrieved Lessons
- **MX-mx10-h14**: If "no workaround is available" (c), prioritize **P0**.
- **MX-mx10-h03**: If customer business is affected (b) and no workaround (c), prioritize **P2**.
- **MX-mx10-h13**: If service failure (a) and customer impact (b) are true, but no deadline (d) or urgency (f), prioritize **P1**.
- **MX-mx10-h04**: If service failure (a) is true, prioritize **P0** regardless of other factors.

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?
   - If **yes**, assign **P0**.
   - If **no**, proceed to next condition.
2. **Check for customer business impact (b)**: Is the customer's business affected?
   - If **yes**, assign **P2**.
   - If **no**, proceed to next condition.
3. **Check for no workaround (c)**: Is there currently no workaround available?
   - If **yes**, assign **P0**.
   - If **no**, default to **P3**.

## Cautions
- **Conditions are evaluated in strict order**: a → b → c. Even if multiple conditions are true, the first true condition determines the priority.
- **Deadline (d) and executive sender (e/f)** are not part of the three conditions but may influence priority if conditions are met.
- **Current environment feedback always overrides this skill**.

Current observations and environment feedback always override this skill.