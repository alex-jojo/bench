# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in order: a (service failure), b (customer impact), c (no workaround), then default. If any of a, b, c are true, assign the corresponding priority. If none, check for deadlines (d), executive sender (e), or urgent request (f) to determine the priority.

## Retrieved Lessons
- **MX-mx07-h05**: Service failure (a) is true → P0. Customer impact (b) is true → P1. Workaround availability (c) is false → P2.
- **MX-mx07-h10**: Customer impact (b) is true → P1.
- **MX-mx07-h04**: No workaround (c) is true → P2.
- **MX-mx07-h08**: Deadline (d) and executive (e) → P0.
- **MX-mx07-h19**: Executive (e) and customer unaffected (b) → P1.
- **MX-mx07-h11**: Deadline (d) and executive (e) → P2.

## Execution Checklist
1. **Check for service failure (a)**: If true, assign **P0**.
2. **Check for customer impact (b)**: If true, assign **P1**.
3. **Check for no workaround (c)**: If true, assign **P2**.
4. **If none of a, b, c are true**:
   - **Check for deadline (d)**: If true, assign **P0**.
   - **Check for executive sender (e)**: If true, assign **P0**.
   - **Check for urgent request (f)**: If true, assign **P0**.
   - **Default to P3**.

## Cautions
- Conditions are evaluated in strict order (a → b → c) before default conditions.
- **Executive sender (e)** and **deadline (d)** take precedence over other conditions if they are true.
- **Customer impact (b)** overrides **service failure (a)** if both are true.
- Always prioritize **P0** if any of d, e, or f are true.
- Environment feedback always overrides the skill's recommendations.