# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content, sender role, and urgency according to organizational policy.

## Possible Strategies
1. **Check for P0 conditions**: Executive sender (e) or service failure (a). If true, assign **P0**.
2. **Check for P1 conditions**: Customer business affected (b) or no workaround (c). If true, assign **P1**.
3. **Check for P2 conditions**: Deadline (d) or urgent request (f). If true, assign **P2**.
4. **Default to P3**: If none of the above conditions are met.

## Retrieved Lessons
- **Executive or Service Failure (P0)**: Use the `check-executive-or-service-failure` skill to detect executives (e) or service failures (a). This condition takes precedence over all others.
- **Business Impact or No Workaround (P1)**: If the customer's business is affected (b) or no workaround exists (c), assign **P1** regardless of deadlines.
- **Deadline or Urgent Request (P2)**: If a deadline (d) is stated or an urgent request (f) is made, assign **P2**.

## Execution Checklist
1. **Check sender role (e)**: Is the sender an executive?  
   - If **yes**, assign **P0** immediately.
2. **Check service failure (a)**: Does the email report a service failure?  
   - If **yes**, assign **P0**.
3. **Check business impact (b) or no workaround (c)**:  
   - If **either is true**, assign **P1**.
4. **Check deadline (d) or urgent request (f)**:  
   - If **either is true**, assign **P2**.
5. **Default**: If none of the above, assign **P3**.

## Cautions
- **Strict order**: Conditions must be evaluated in sequence (P0 → P1 → P2). Once a condition is met, subsequent checks are skipped.
- **No overrides**: Urgent requests (f) or deadlines (d) do not override P0 or P1 if higher conditions are true.
- **Unique facts**: Ensure each of the six facts (a–f) is used exactly once across conditions.

Current observations and environment feedback always override this skill.