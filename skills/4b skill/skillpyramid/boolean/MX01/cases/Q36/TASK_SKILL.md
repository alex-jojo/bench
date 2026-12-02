# Email Priority Determination Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate conditions in order: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request). The first true condition determines the priority. If none are true, assign P3.

## Retrieved Lessons
- MX-mx01-priority-determination (uses condition-based hierarchy for email priority)

## Execution Checklist
1. **Check a (Service failure)**: If true, assign **P0**.
2. **Check b (Customer's business affected)**: If true, assign **P1**.
3. **Check c (No workaround available)**: If true, assign **P2**.
4. **Check d (Deadline)**: If true, assign **P0**.
5. **Check e (Executive sender)**: If true, assign **P0**.
6. **Check f (Urgent request)**: If true, assign **P0**.
7. **Default**: If none of the above, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Ensure the email content is fully parsed for all conditions.

Current observations and environment feedback always override this skill.