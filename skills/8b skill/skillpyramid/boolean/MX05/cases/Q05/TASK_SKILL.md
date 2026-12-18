# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, business impact, deadline, executive sender, and urgent requests according to organizational policies.

## Possible Strategies
1. Check for service failure (a) using the service-failure-p0-trigger skill
2. If no service failure, evaluate executive sender (e) and urgent request (f)
3. If no executive/urgent request, check for deadline (d) or business impact (b)
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Service failure (a) triggers P0 regardless of workaround availability
- Executive sender (e) with urgent request (f) triggers P0
- Deadline (d) or business impact (b) triggers P1
- No high-priority conditions defaults to P3

## Execution Checklist
1. **Check service failure**: Use service-failure-p0-trigger to confirm service failure (a)
   - If confirmed, assign **P0** and exit
2. **Check executive/urgent request**: 
   - If sender is executive (e) AND email requests urgent action (f), assign **P0**
3. **Check deadline/business impact**: 
   - If deadline (d) is stated, assign **P1**
   - If customer's business is affected (b), assign **P1**
4. **Default**: If none of the above, assign **P3**

## Cautions
- Service failure (a) takes precedence over all other conditions
- Ensure urgent request (f) is explicitly stated (not implied by deadline)
- Business impact (b) only triggers P1 when combined with no workaround (c)
- Default to P3 only when all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.