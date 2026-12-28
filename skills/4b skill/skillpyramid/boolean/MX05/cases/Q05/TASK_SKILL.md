# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against the three primary conditions (a, b, c) in order. If none are met, assess deadlines (d), sender role (e), and urgent requests (f).

## Retrieved Lessons
- **MX-mx05-h19**: Deadlines (d) and urgent requests (f) are prioritized over other factors when applicable.
- **MX-mx05-h01**: Default priority is P3 if none of the three conditions (a, b, c) are true.
- **MX-mx05-h14**: Executive status (e) and deadlines (d) increase urgency, but no workaround (c) takes precedence in the three conditions.

## Execution Checklist
1. **Check for service failure (a)**: If true, assign **P0**.
2. **Check if customer's business is affected (b)**: If true, assign **P0**.
3. **Check if no workaround is available (c)**: If true, assign **P2**.
4. **If none of the above are true**:
   - **Check for deadline (d)**: If true, assign **P3**.
   - **Check if sender is an executive (e)**: If true, assign **P0**.
   - **Check if urgent request (f)**: If true, assign **P1**.
   - **Default**: Assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Default logic must account for all six facts (a, b, c, d, e, f).
- Ambiguities in the email (e.g., "unaffected" vs. "proceeding normally") may require further clarification.
- Always prioritize the first true condition in the ordered list.