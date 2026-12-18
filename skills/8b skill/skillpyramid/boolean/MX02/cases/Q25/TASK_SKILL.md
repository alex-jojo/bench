# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## Possible Strategies
1. Extract key facts from the email content
2. Check if service failure (a) and business impact (b) are both true → P0
3. If not, check for deadline (d) with executive sender (e) → P0
4. If not, check for no workaround (c) or urgent request (f) → P1
5. If not, check for executive sender (e) or urgent request (f) → P2
6. Default to P3 if all conditions are false

## Retrieved Lessons
- Use the standardized condition-priority-evaluation framework from mx-email-priority
- Prioritize service failure (a) and business impact (b) as the highest priority conditions
- Treat deadlines (d) as secondary to service failure/business impact
- Recognize that no workaround (c) and urgent requests (f) are critical but lower priority than service failure

## Execution Checklist
- Verify service failure (a) is explicitly stated in the email
- Confirm business impact (b) is clearly indicated (customer work blocked)
- Check for deadline (d) only if prior conditions are false
- Ensure no workaround (c) is mentioned when applicable
- Confirm sender is not an executive (e) and no urgent request (f) is explicitly stated

## Cautions
- Conditions must be evaluated in strict order: a/b > d > c/f > e/f
- Deadline (d) only applies if service failure/business impact conditions are false
- Executive sender (e) and urgent request (f) only override if earlier conditions are false
- Always verify all six facts (a, b, c, d, e, f) are accounted for in evaluation

Current observations and environment feedback always override this skill.