# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority of an email based on sender role and condition evaluation for service failure scenarios.

## Possible Strategies
1. Check if the sender is an executive (e). If true, assign P0.
2. If not an executive, evaluate conditions a (service failure), b (customer affected), and c (no workaround) in order. The first true condition determines the priority: a → P0, b → P1, c → P2. If none apply, default to P3.
3. Consider deadlines (d) and urgent requests (f) only if they conflict with other conditions, but they are not part of the priority calculation in this skill.

## Retrieved Lessons
- **MX-mx01-h05**: Executive role (e) immediately overrides all other conditions.
- **MX-mx01-h11**: Conditions a, b, c must be evaluated in strict order (a → b → c).
- **email-priority-determination**: Default priority is P3 when no conditions apply.

## Execution Checklist
- **Check sender role (e)**: Is the sender an executive? (True in this case)
  - If true → Assign **P0**.
- **Else, evaluate conditions**:
  - **Condition a (service failure)**: Is the email reporting a service failure? (True in this case)
    - If true → Assign **P0**.
  - **Condition b (customer affected)**: Is the customer's business affected? (False in this case)
    - If true → Assign **P1**.
  - **Condition c (no workaround)**: Is there no workaround available? (True in this case)
    - If true → Assign **P2**.
  - If none of a, b, c are true → Assign **P3**.

## Cautions
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order (a → b → c).
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.
- Current observations and environment feedback always override this skill.