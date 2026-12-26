# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on specific conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request, including delegation to executive urgency override logic.

## Possible Strategies
1. Check for service failure (a) or deadline (d). If either is true, assign P0.
2. If not, check for customer impact (b) or executive sender (e). If either is true, assign P1.
3. If not, check for no workaround (c) or urgent request (f). If either is true, assign P2.
4. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx11-h17**: Evaluates service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f) in order to assign P0, P1, P2, or P3.
- **MX-mx11-h19**: Uses a structured workflow to prioritize emails based on deadlines, executive sender, urgent requests, and customer impact.
- **executive-urgent-priority-override**: Overrides default priority when an executive sender (e) explicitly requests urgent action (f) and no other conditions (a, b, c, d) apply.
- **MX-mx11-h11**: Prioritizes emails with service failure (a) or deadline (d) as P0, and uses override logic for executive urgency when no other conditions apply.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - If true → Assign **P0**.
2. **Check deadline (d)**: Does the email state a deadline?  
   - If true → Assign **P0**.
3. **Check customer impact (b)**: Is the customer's business affected?  
   - If true → Assign **P1**.
4. **Check executive sender (e)**: Is the sender an executive?  
   - If true → Assign **P1**.
5. **Check no workaround (c)**: Is there no workaround available?  
   - If true → Assign **P2**.
6. **Check urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - If true → Assign **P2**.
7. **Default**: If none of the above conditions are met → Assign **P3**.

## Cautions
- **Condition order matters**: Evaluate conditions in the specified sequence. Earlier conditions override later ones.
- **Executive urgency override**: Only applies when e and f are true with a, b, c, d all false. In this case, d is true, so override logic does not apply.
- **Deadline precedence**: A stated deadline (d) always takes priority over other factors like customer impact or executive sender.
- **Urgent request (f)**: Even if e is true, f overrides only when no other conditions (a, b, c, d) are true. In this case, d is true, so f is not a determining factor.
- **Default fallback**: Use P3 only when all conditions are false. Ensure all six facts (a, b, c, d, e, f) are applied exactly once across the conditions.

Current observations and environment feedback always override this skill.