# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by assessing service failure, business impact, urgency, and other organizational policies to assign P0-P3.

## Possible Strategies
1. Check if service failure (a) and business impact (b) are reported
2. Verify no workaround (c) exists if primary conditions fail
3. Detect deadlines (d), executive sender (e), or urgent requests (f) as secondary conditions
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Use the standardized condition-priority-evaluation framework from mx-email-priority
- Prioritize service failure (a) and business impact (b) as primary conditions
- Treat urgent requests (f) as secondary when primary conditions fail
- Maintain strict condition evaluation order from condition-priority-evaluation

## Execution Checklist
- Check if service failure (a) is explicitly stated in the email body
- Verify business impact (b) through customer work blockage confirmation
- Confirm no workaround (c) is available for the request
- Detect explicit deadlines (d) or executive sender (e) in the email metadata
- Identify urgent requests (f) through explicit "urgent" or "immediate action" language
- Apply priority based on first true condition from condition-priority-evaluation

## Cautions
- Conditions must be evaluated in strict order: a > b > c > d/e/f
- Executive sender (e) and urgent requests (f) only override if all primary conditions (a-c) are false
- Ensure all six facts (a, b, c, d, e, f) are accounted for in evaluation
- Do not apply deadlines (d) unless all prior conditions are false

Current observations and environment feedback always override this skill.