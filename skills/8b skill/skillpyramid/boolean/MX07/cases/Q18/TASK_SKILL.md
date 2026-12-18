# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and urgent requests according to organizational policy.

## Possible Strategies
1. Check for service failure (a) and business impact (b) first
2. Evaluate deadline (d) if no service failure
3. Check for executive sender (e) or explicit urgent request (f) if no deadline
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Use detect-explicit-urgent-request to identify P0 triggers
- Prioritize service failures (a) and business impact (b) over deadlines (d)
- Treat explicit urgent requests (f) as overriding all other conditions
- Default to P3 when no critical conditions are met

## Execution Checklist
1. **Check service failure (a) and business impact (b)**:
   - Does the email report a service failure? ✅ Yes
   - Is the customer's business affected? ✅ Yes
   - → Condition (a AND b) is true → Assign **P0**

2. **Verify deadline (d)**:
   - Is there a stated deadline? ✅ Yes (November 10 at 09:00)
   - However, since condition 1 is already true, deadline is not evaluated

3. **Check executive sender (e) or urgent request (f)**:
   - Is the sender an executive? ❌ No (Project Specialist)
   - Is there an explicit urgent request? ❌ No (request to follow usual schedule)

4. **Default to P3 if all conditions fail**:
   - Not applicable here

## Cautions
- Assumes standard policy rules where service failures and business impact take precedence
- Explicit urgent requests (f) always override other conditions
- Deadline (d) only matters if no service failure or business impact is present
- Default to P3 only when none of the evaluated conditions are met

Current observations and environment feedback always override this skill.