# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority based on organizational policies by evaluating urgent requests, service failures, and business impact.

## Possible Strategies
1. Check for explicit urgent request indicators (f)
2. Evaluate service failure (a) and business impact (b)
3. Check for deadline (d)

## Retrieved Lessons
- **detect-explicit-urgent-request**: Identifies urgent request indicators to trigger P0 priority
- **mx-mx07-h09**: Prioritizes urgent requests over other factors
- **mx07-h05-priority**: Evaluates service failure and business impact for P1

## Execution Checklist
1. **Check for explicit urgent request (f)**:
   - Look for phrases like "urgent", "immediately", or "act now"
   - In this email: No explicit urgent request found (f = false)

2. **Evaluate service failure (a) and business impact (b)**:
   - Service failure: Confirmed (a = true)
   - Business impact: Customer work unaffected (b = false)
   - Since service failure is true, assign P1

3. **Check for deadline (d)**:
   - No deadline mentioned (d = false)

## Cautions
- Conditions are evaluated in strict order: f > a/b > d
- Default P3 only if all conditions are false
- Executive sender (e) and workaround availability (c) are secondary factors
- This email has a service failure (a = true) but no urgent request (f = false), so P1 is assigned

Current observations and environment feedback always override this skill.