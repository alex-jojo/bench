# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by analyzing service failures, business impact, deadlines, executive involvement, and urgent requests using a standardized evaluation framework.

## Possible Strategies
1. Extract key facts from the email content
2. Evaluate conditions in order: 
   - (a AND b) OR (d AND e) → P0
   - (c OR f) → P1
   - (e OR f) → P2
3. Default to P3 if all conditions are false

## Retrieved Lessons
- Condition-priority-evaluation: Prioritize based on the first true condition from the shared evaluation logic
- mx-email-deadline-priority: Handle emails with deadlines using the standardized framework
- mx-mx02-h16: Assign P1 when no workaround is available and other conditions are false

## Execution Checklist
- Check if service failure (a) and business impact (b) are both true, or deadline (d) and executive sender (e) are both true → P0
- If no such conditions, check if no workaround (c) or urgent request (f) is true → P1
- If no prior conditions, check if executive sender (e) or urgent request (f) is true → P2
- If none of the above, default to P3

## Cautions
- Conditions must be evaluated in strict order
- Ensure all six facts (a, b, c, d, e, f) are used exactly once
- Default to P3 only when all conditions fail

Current observations and environment feedback always override this skill.