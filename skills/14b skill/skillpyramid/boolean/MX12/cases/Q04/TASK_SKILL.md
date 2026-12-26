# Email Priority Hierarchy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the urgency priority (P0-P3) of an email by evaluating structured conditions in a predefined order, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in strict sequence: a → b → c → d → e → f. Assign priority based on the first true condition. If no conditions are met, default to P3.

## Retrieved Lessons
- **email-priority-hierarchy-abstract-framework**: Generalized condition evaluation framework with strict hierarchical order.
- **email-priority-determination-via-condition-hierarchy**: Sequential condition checking methodology with explicit priority rules.
- **email-priority-hierarchy-abstract-pattern**: Hierarchical priority determination pattern with explicit condition precedence.

## Execution Checklist
1. **Check service failure + customer impact + no workaround**:
   - If all true → Assign **P0**.
   - If false, proceed.
2. **Check customer impact + executive sender**:
   - If both true → Assign **P1**.
   - If false, proceed.
3. **Check deadline + executive sender**:
   - If both true → Assign **P1**.
   - If false, proceed.
4. **Check urgent action request**:
   - If true → Assign **P0**.
   - If false, proceed.
5. **Default to P3** if no conditions are met.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Overrides depend on explicit policy (e.g., **f** alone can trigger **P0**, but **d AND e** may not).
- Lower-priority conditions (e.g., deadlines or sender role) cannot override higher-priority conditions (e.g., service failure + impact) once a condition is matched.
- **Workaround availability (¬c)** and **deadlines (d)** interact differently with urgency requests (f).
- **Service failure (a)** and **customer impact (b)** are prioritized over deadlines (d) and sender role (e).

Current observations and environment feedback always override this skill.