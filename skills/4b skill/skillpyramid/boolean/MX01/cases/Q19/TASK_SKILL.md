# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition dictates the priority. If all conditions are false, use the default priority.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Evaluates conditions a-f in order. Assigns P0 for service failure (a), P1 for customer impact (b), P2 for no workaround (c), P0 for deadline (d), P0 for executive sender (e), and P0 for urgent request (f). Defaults to P3 if none are true.

## Execution Checklist
1. **Check a (Service failure)**: If the email reports a service failure, assign **P0**.
2. **Check b (Customer's business affected)**: If the customer's business is impacted, assign **P1**.
3. **Check c (No workaround available)**: If no workaround is available, assign **P2**.
4. **Check d (Deadline)**: If a deadline is stated, assign **P0**.
5. **Check e (Executive sender)**: If the sender is an executive, assign **P0**.
6. **Check f (Urgent request)**: If the sender explicitly requests urgent action, assign **P0**.
7. **Default**: If none of the above, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Executive sender (e) and urgent request (f) are not part of the initial three conditions but may override lower-priority conditions if true.
- Always prioritize the first true condition in the hierarchy. Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Current observations and environment feedback always override this skill.