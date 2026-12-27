# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the priority of an email based on service failure, customer impact, workaround availability, deadline, sender role, and urgency. Assign a priority level (P0, P1, P2, or P3) based on the first true condition in the specified sequence.

## Possible Strategies
1. Check if (a AND b) OR c is true. If true, assign P0.
2. Else, check if d is true. If true, assign P0.
3. Else, check if e OR f is true. If true, assign P0.
4. Else, assign P3.

## Retrieved Lessons
- **MX-mx10-h19**: If service failure (a) is explicitly stated, assign P0 regardless of other conditions.
- **EmailPriorityEvaluator**: Evaluates conditions in order (a → c → b → d → e → f) and assigns priority based on the first true condition.
- **MX-mx10-h18**: When (a AND b) OR c is true, assign P0.

## Execution Checklist
- **Check condition 1**: (a AND b) OR c. If true, assign P0.
- **Check condition 2**: d (deadline). If true, assign P0.
- **Check condition 3**: e OR f (executive sender or urgent request). If true, assign P0.
- **Default**: Assign P3 if none of the conditions are true.

## Cautions
- Conditions must be evaluated in strict order: (a AND b) OR c → d → e OR f.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- If a service failure (a) is explicitly stated, prioritize P0 even if other conditions suggest lower priority.
- The default (P3) applies only when all conditions are false.
- Current observations and environment feedback always override this skill.