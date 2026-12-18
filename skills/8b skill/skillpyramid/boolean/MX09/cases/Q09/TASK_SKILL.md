# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content and organizational policy.

## Possible Strategies
1. Check if the sender is an executive (e) or reports a service failure (a) → **P0**
2. If not, check for explicit deadline (d) → **P2**
3. If not, check if customer's business is affected (b) → **P1**
4. Default to **P3** if none of the above apply

## Retrieved Lessons
- **executive-or-service-failure-p0**: P0 for executives/service failures
- **mx09-h17-deadline-priority**: P2 for deadlines unless overridden
- **check-executive-or-service-failure**: Base condition evaluation

## Execution Checklist
1. **Check Executive/Service Failure (P0)**:
   - Is the sender an executive? (Yue Lin is COO → **Yes**)
   - Does the email report a service failure? ("internal processing service has failed" → **Yes**)
   - **Result**: P0 priority (executive + service failure)

2. **Deadline Check (P2)**:
   - Is there a stated deadline? ("delivery must be completed by 09:00 on November 10" → **Yes**)
   - However, **P0 takes precedence** over deadlines

3. **Business Impact Check (P1)**:
   - Is the customer's business affected? ("customer has confirmed their work is blocked" → **Yes**)
   - But **P0 is already triggered**, so this is not evaluated

4. **Default (P3)**:
   - No conditions apply here

## Cautions
- Executive/service failure (e/a) overrides deadlines (d)
- Urgent requests (f) are not explicitly stated here
- Workaround availability (c) is not relevant when P0 is triggered
- Always verify sender role and service failure explicitly in the email content

Current observations and environment feedback always override this skill.