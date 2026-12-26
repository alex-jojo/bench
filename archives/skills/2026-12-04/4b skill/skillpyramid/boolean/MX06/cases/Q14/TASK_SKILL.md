# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check if service failure (a) is true.
2. Check if customer's business is affected (b) is true.
3. Check if no workaround is available (c) is true.
4. Check if deadline is stated (d) is true.
5. Check if sender is executive (e) is true.
6. Check if urgent action is explicitly requested (f) is true.

## Retrieved Lessons
- **MX-mx06-h15**: If customer's business is affected (b) and no workaround is available (c), priority is P1.
- **MX-mx06-h12**: Service failure (a) directly elevates priority to P0.
- **MX-mx06-h20**: Service failure (a) with no customer impact (b) and no workaround (c) results in P1.
- **MX-mx06-h18**: Executive sender (e) with urgent request (f) overrides service failure (a) for P0.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure? (False in this case)
2. **Check customer impact (b)**: Is the customer's business affected? (True, as their work is blocked)
3. **Check no workaround (c)**: Is there no available workaround? (True, as stated in the email)
4. **Check deadline (d)**: Is a deadline stated? (False, as no date is agreed)
5. **Check executive sender (e)**: Is the sender an executive? (False, sender is a Project Specialist)
6. **Check urgent request (f)**: Is urgent action explicitly requested? (True, "This is urgent. Please act immediately...")

## Cautions
- Condition order is critical. Conflicting facts (e.g., service failure vs. customer impact) require explicit prioritization rules.
- Default P3 applies only when none of a-f are true.
- If a deadline (d) or urgent request (f) is present, they may override lower-priority conditions.
- The sender's role (e) and explicit urgency (f) are additional factors but are not part of the primary three conditions (a, b, c).