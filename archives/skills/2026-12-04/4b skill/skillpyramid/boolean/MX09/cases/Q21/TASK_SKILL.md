# Email PriorityEvaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions evaluated in order: a (service failure), b (customer affected), c (no workaround), d (deadline), e (executive), f (urgent request). If none are true, default to P3.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Check if the customer's business is affected (b). If true, assign P1.
3. Check if no workaround is available (c). If true, assign P2.
4. Check if a deadline is mentioned (d). If true, assign P1.
5. Check if the sender is an executive (e). If true, assign P0.
6. Check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **MX-mx09-h14**: Service failure (a) → P0.
- **MX-mx09-h17**: Customer affected (b) → P1.
- **MX-mx09-h11**: Default (no conditions met) → P3.
- **MX-mx09-h09**: Executive (e) → P0.
- **MX-mx09-h16**: Customer affected (b) → P3.

## Execution Checklist
1. **Check a (service failure)**: Is the internal service reported as failing? If true, priority is P0.
2. **Check b (customer affected)**: Is the customer's work blocked? If true, priority is P1.
3. **Check c (no workaround)**: Is a workaround available? If false, priority is P2.
4. **Check d (deadline)**: Is a deadline mentioned? If true, priority is P1.
5. **Check e (executive)**: Is the sender an executive? If true, priority is P0.
6. **Check f (urgent request)**: Does the sender ask for immediate action? If true, priority is P0.
7. **Default**: If none of the above conditions are true, priority is P3.

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the priority.
- The default (P3) applies only when all conditions are false.
- Ensure the email's content is accurately interpreted to avoid misclassification.
- Ambiguities in the email (e.g., "usual schedule") may affect the evaluation of urgent requests (f).