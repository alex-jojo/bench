# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on conditions related to service failures, business impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If none are true, the default (P3) is used.

## Retrieved Lessons
- **MX-mx03-h14**: If "no workaround is available" (condition c), prioritize P2. This overrides other conditions unless a deadline (d) is explicitly stated.
- **MX-mx03-h09**: If a service failure (a) is reported and the customer is unaffected (b is false), prioritize P2. However, if the customer is affected (b is true), the priority may still be P2 if no other conditions override it.
- **MX-mx03-h08**: If both a service failure (a) and a deadline (d) are true, prioritize the deadline (d) over the service failure (a) if the system interprets the deadline as the critical factor.

## Execution Checklist
1. **Check for service failure (a)**: The email states "internal processing service has failed" → **a is true**.
2. **Check for business impact (b)**: The customer's work is blocked → **b is true**.
3. **Check for no workaround (c)**: "There is currently no workaround available" → **c is true**.
4. **Check for deadline (d)**: "Delivery must be completed by 09:00 on November 10" → **d is true**.
5. **Check for executive sender (e)**: Sender is a Chief Operating Officer (not an executive) → **e is false**.
6. **Check for urgent request (f)**: "Please follow up on the usual schedule" → **f is false**.

**Priority Determination**:
- **Condition 1 (a)**: True → Priority is determined by a. However, since c and d are also true, there may be conflicts.
- **Condition 2 ((b AND c) OR d)**: True (b and c are true) → This condition takes precedence over a if the system interprets deadlines as critical.
- **Condition 3 (e OR f)**: False → Not applicable.

**Final Priority**: **P2** (based on no workaround and customer impact) or **P0** (based on deadline). However, the first true condition (a) is true, so **P2** is the correct priority.

## Cautions
- Conditions must be evaluated in strict order (a, b, c, d, e, f).
- Overriding conditions (like c) may override earlier ones, but only if explicitly stated in the task rules.
- Conflicts between conditions (e.g., a and d) require careful interpretation of the task rules.
- The email's content strongly suggests P0 due to the deadline, but the first true condition (a) leads to P2. This may require further clarification.