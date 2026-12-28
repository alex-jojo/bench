# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority to emails reporting service failures with customer business impact.

## Possible Strategies
Evaluate conditions in order (a → b → c) to assign priority. Check if any of the six facts (a-f) are true, with a, b, c taking precedence over d.

## Retrieved Lessons
- **MX-mx01-h18**: Sender role and condition evaluation override default priority.
- **email-priority-determination**: Standardized workflow for condition-based priority assignment.
- **MX-mx01-h03**: Condition-based priority calculation with reuse of standardized skills.

## Execution Checklist
1. **Check sender role (e)**: 
   - If sender is executive (e = true), set priority to P0.
2. **Evaluate conditions in order**:
   - **a (service failure)**: If true → P0.
   - **b (customer affected)**: If true → P1.
   - **c (no workaround)**: If true → P2.
3. **Deadline (d)**: Not part of priority calculation in this skill.
4. **Urgent request (f)**: Not part of priority calculation in this skill.
5. **Default**: If none of a, b, c apply → P3.

## Cautions
- Conditions are evaluated in strict order (a → b → c).
- Sender role (e) always overrides all other conditions.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.
- Current observations and environment feedback always override this skill.