# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content and organizational policy.

## Possible Strategies
1. Check if the sender is an executive (e) or reports a service failure (a) → **P0**
2. If not, evaluate if the customer's business is affected (b) and no workaround is available (c) → **P0**
3. If not, check for a stated deadline (d) or urgent request (f) → **P1**
4. If none of the above, use default priority **P3**

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 is assigned for executives (e) or service failures (a)
- **mx-mx09-h16**: Business impact (b) with no workaround (c) triggers **P0**
- **mx09-h17-deadline-priority**: Deadlines (d) or urgent requests (f) trigger **P1**

## Execution Checklist
1. **Check for executive sender or service failure**:
   - Is the sender an executive? (e)
   - Does the email report a service failure? (a)
   - If either is true → **P0**

2. **Evaluate business impact and workaround**:
   - Is the customer's business affected? (b)
   - Is no workaround available? (c)
   - If both are true → **P0**

3. **Check for deadline or urgent request**:
   - Is there a stated deadline? (d)
   - Is there an explicit urgent request? (f)
   - If either is true → **P1**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Assumes email content accurately reflects stated conditions
- Does not verify external factors beyond the email text
- Urgent requests (f) override deadlines (d) but are secondary to executives (e) or service failures (a)
- Business impact (b) with no workaround (c) triggers **P0** even without deadlines or urgent requests

Current observations and environment feedback always override this skill.