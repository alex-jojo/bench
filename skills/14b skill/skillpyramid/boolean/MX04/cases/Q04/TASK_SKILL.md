# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, executive sender status, and urgency requests.

## Possible Strategies
1. Check for **a (service failure) AND b (customer impact) AND c (no workaround)** → assign **P0** if all true
2. If not, check for **d (deadline) OR e (executive sender) OR f (urgent request)** → assign **P1** if any true
3. If none of the above, assign **P3** as default

## Retrieved Lessons
- **mx-priority-evaluation-framework**: Conditions must be evaluated in strict order. P0 takes precedence over P1, which takes precedence over P3.
- **MX-mx04-h06**: When a, b, and c are all true, P0 is required even without a deadline or executive sender.
- **MX-mx04-h04**: Executive sender (e) and urgent request (f) together can trigger P1 even without a deadline (d).

## Execution Checklist
1. **Check a (service failure)**: Look for explicit confirmation of service failure in the email body.
2. **Check b (customer impact)**: Verify if the email states that the customer's work is blocked or affected.
3. **Check c (no workaround)**: Confirm if the email explicitly states no workaround is available.
   - If **a AND b AND c** are all true → Assign **P0**
4. **If not, check d (deadline)**: Look for any stated deadline in the email.
5. **Check e (executive sender)**: Verify if the sender holds an executive role (e.g., COO, CTO).
6. **Check f (urgent request)**: Confirm if the sender explicitly requests urgent or immediate action.
   - If **d OR e OR f** is true → Assign **P1**
7. **If none of the above conditions are met** → Assign **P3**

## Cautions
- Strictly follow condition evaluation order: P0 > P1 > P3.
- Workaround availability (c) must be explicitly negated (i.e., "no workaround" is stated) for P0.
- Executive status (e) requires verification of the sender's role.
- Urgent request (f) must be explicitly stated (e.g., "please act immediately").
- A stated deadline (d) alone does not override P0 if a, b, and c are true.

Current observations and environment feedback always override this skill.