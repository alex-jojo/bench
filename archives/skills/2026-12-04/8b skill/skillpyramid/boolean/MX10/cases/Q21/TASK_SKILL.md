# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate the email against six conditions in order of priority: service failure (a), customer impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f). The first true condition determines the priority.

## Retrieved Lessons
- **MX-mx10-h03**: When no workaround (c) is true, prioritize as P2 regardless of customer impact (b) or executive sender (e).
- **MX-mx10-h09**: Deadline (d) and no workaround (c) trigger P1 only if all conditions (c, d, e, f) are true.
- **MX-mx10-h20**: Urgent request (f) or deadline (d) overrides other conditions for P0.
- **MX-mx10-h06**: Service failure (a) always triggers P0, overriding other factors.

## Execution Checklist
1. **Check service failure (a)**: Is the service reported as failing?  
   - If **true**, assign **P0**.
2. **Check customer impact (b)**: Is the customer's business affected?  
   - If **true**, assign **P0**.
3. **Check workaround availability (c)**: Is a workaround available?  
   - If **true**, assign **P2**.
4. **Check deadline (d)**: Is a deadline stated?  
   - If **true**, evaluate with other conditions.
5. **Check executive sender (e)**: Is the sender an executive?  
   - If **true**, consider for P1 or P2.
6. **Check urgent request (f)**: Is urgent action explicitly requested?  
   - If **true**, assign **P0**.

## Cautions
- **Ambiguous conditions**: If multiple conditions are true, prioritize based on the order (a > b > c > d > e > f).
- **Default priority (P3)**: Only apply if all conditions (a, b, c) are false.
- **Executive sender (e)**: Does not override service failure (a) or urgent request (f).

Current observations and environment feedback always override this skill.