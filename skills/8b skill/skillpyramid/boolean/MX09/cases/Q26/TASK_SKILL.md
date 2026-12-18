# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content and the organization's policy.

## Possible Strategies
1. Check if the sender is an executive (e) or reports a service failure (a) → **P0**
2. If not, check if the customer's business is affected (b) and no workaround is available (c) → **P2**
3. If not, check for a stated deadline (d) or urgent request (f) → **P1**
4. If none of the above, use the default priority **P3**

## Retrieved Lessons
- **executive-or-service-failure-p0**: Prioritize **P0** for executive senders (e) or service failures (a)
- **mx-mx09-h16**: Evaluate conditions in sequence: e/a → P0, b/c → P2, d/f → P1, default P3
- **mx-mx09-h17-deadline-priority**: Assign **P2** for deadlines (d) unless overridden by e/a
- **check-executive-or-service-failure**: Base **P0** on e/a conditions

## Execution Checklist
1. **Check for executive sender (e) or service failure (a)**:
   - If true → Assign **P0**
2. **If not**, **check for business impact (b) and no workaround (c)**:
   - If both true → Assign **P2**
3. **If not**, **check for deadline (d) or urgent request (f)**:
   - If true → Assign **P1**
4. **If none of the above**, Assign **P3**

## Cautions
- Conditions must be evaluated in strict order
- Urgent requests (f) override deadlines (d) only when no higher conditions apply
- Ensure all six facts (a-f) are analyzed before defaulting to P3

Current observations and environment feedback always override this skill.