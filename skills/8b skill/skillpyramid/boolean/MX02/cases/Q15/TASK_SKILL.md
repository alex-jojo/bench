# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## Possible Strategies
1. Extract key facts from the email content.
2. Evaluate conditions in order: 
   - (a AND b) OR (d AND e) → P0
   - (c OR f) → P1
   - (e OR f) → P2
3. Default to P3 if all conditions are false.

## Retrieved Lessons
- **mx-email-priority**: Use standardized condition-checking framework for priority mapping.
- **condition-priority-evaluation**: Apply ordered condition checks with clear priority mapping.
- **mx-mx02-h16**: Prioritize emails with no workaround (c = true) when other conditions fail.

## Execution Checklist
- **Check condition 1**: (a AND b) OR (d AND e) → P0
  - a = false (service is running normally)
  - b = true (customer's work is blocked)
  - d = true (deadline: 09:00 November 10)
  - e = true (sender is executive)
  - (d AND e) = true → **Assign P0**
- **If condition 1 false**, check condition 2: (c OR f) → P1
  - c = true (no workaround available)
  - f = true (explicit urgent request)
  - (c OR f) = true → **Assign P1**
- **If condition 2 false**, check condition 3: (e OR f) → P2
  - e = true → **Assign P2**
- **Default**: If all conditions false, assign P3.

## Cautions
- Executive sender (e) and urgent requests (f) override other factors when true.
- Ensure all six facts (a, b, c, d, e, f) are evaluated exactly once in order.
- Ambiguous conditions may require re-evaluation based on explicit email content.

Current observations and environment feedback always override this skill.