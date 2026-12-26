# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P0.
3. If neither a nor b is true, evaluate if (c AND d AND e AND f) is true. If true, assign P1.
4. If all conditions are false, default to P3.

## Retrieved Lessons
- **MX-mx10-h09**: Service failure (a) takes precedence over other factors. If a is true, P0 is assigned regardless of customer impact (b) or deadlines (d).
- **MX-mx10-h20**: Urgent requests (f) and deadlines (d) elevate priority but only override other conditions if a is false.
- **MX-mx10-h03**: Executive senders (e) and customer impact (b) can influence priority but are secondary to service failures (a) or no workarounds (c).
- **MX-mx10-h06**: Service failures (a) directly map to P0, overriding other conditions like customer impact (b) or deadlines (d).

## Execution Checklist
1. **Check service failure (a)**: 
   - If true → **Label: P0**
2. **Check customer impact (b)**: 
   - If true → **Label: P0**
3. **Check (c AND d AND e AND f)**: 
   - If all true → **Label: P1**
4. **Default**: 
   - If all conditions false → **Label: P3**

## Cautions
- Always evaluate conditions in strict order (a → b → c/d/e/f). 
- Service failure (a) overrides all other conditions.
- Ensure deadlines (d) and urgent requests (f) are explicitly stated in the email body.
- Default to P3 only if no conditions are met.

Current observations and environment feedback always override this skill.