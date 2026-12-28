# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on specific conditions related to service failure, customer impact, workaround availability, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a).
2. Check if the customer's business is affected (b).
3. Check if no workaround is available (c).
4. Check if a deadline is stated (d).
5. Check if the sender is an executive (e).
6. Check if urgent action is requested (f).

Evaluate these conditions in order. The first true condition determines the priority. If none apply, default to P3.

## Retrieved Lessons
- **Deadline (d)**: Critical factor, prioritized over other factors if true.
- **Executive (e)**: May influence priority but is secondary to deadlines.
- **Urgent request (f)**: Overrides other factors if true.
- **Workaround availability (c)**: If no workaround is available, priority is P2.
- **Service failure (a)**: If true, priority is P0 unless overridden by other conditions.
- **Customer impact (b)**: If true, priority is P0 unless overridden by other conditions.

## Execution Checklist
- **Check for service failure (a)**: Is the email reporting a service failure? If true, priority is P0.
- **Check for customer impact (b)**: Is the customer's business affected? If true, priority is P0.
- **Check for no workaround (c)**: Is a workaround unavailable? If true, priority is P2.
- **Check for deadline (d)**: Is a deadline stated? If true, priority is P3.
- **Check for executive (e)**: Is the sender an executive? If true, may influence priority but is secondary to deadlines.
- **Check for urgent request (f)**: Is urgent action explicitly requested? If true, priority is P0.

## Cautions
- Conditions must be evaluated in strict order. Ambiguities in the email (e.g., conflicting facts) require contextual judgment.
- The default (P3) applies only when none of the conditions are met.
- If a deadline (d) is stated, it takes precedence over other factors like executive status (e) or urgent request (f).
- If a workaround is unavailable (c), priority is P2, even if a deadline (d) is stated.
- If a service failure (a) is reported but the customer is unaffected (b) and a workaround exists (c), priority is P1.
- If urgent action is requested (f) and no deadline (d) is stated, priority is P1.