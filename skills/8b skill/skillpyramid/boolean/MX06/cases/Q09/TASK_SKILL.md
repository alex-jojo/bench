# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content, following the organizational policy's ordered conditions.

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0** immediately.
2. **Check for customer impact with no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for deadline (d), executive sender (e), or urgent request (f):** If any of these are present, assign **P1**.
4. **Default to P3:** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **Service failure (a) always overrides other conditions.** If a service failure is explicitly reported, prioritize **P0** regardless of other factors.
- **Customer impact with no workaround (b AND c) triggers P0.** If the customer's work is blocked and no workaround is available, assign **P0**.
- **Deadline (d) and urgent request (f) trigger P1.** If a deadline is stated or an urgent request is made, assign **P1** even if other conditions are met.
- **Executive sender (e) does not override lower-priority conditions.** Only if higher-priority conditions (a or b AND c) are false, then check for e or f.

## Execution Checklist
1. **Identify service failure (a):** Look for explicit mentions of service failure (e.g., "internal processing service has failed").
2. **Check customer impact and no workaround (b AND c):** Confirm the customer's work is blocked and no workaround is available.
3. **Detect deadline (d), executive sender (e), or urgent request (f):** Look for explicit deadlines, executive roles, or urgent requests.
4. **Assign priority:** 
   - **P0** if a or (b AND c) is true.
   - **P1** if d, e, or f is true (but only if a and b AND c are false).
   - **P3** if none of the conditions are met.

## Cautions
- **Service failure (a) always takes precedence.** Even if a deadline is present, a service failure overrides it.
- **Do not assign P0 if service failure is implied but not explicitly stated.** The email must explicitly report a failure.
- **Deadline (d) only triggers P1 if higher-priority conditions are false.** If a is true, d is irrelevant.
- **Executive sender (e) and urgent request (f) only trigger P1 if no higher-priority conditions are met.**

Current observations and environment feedback always override this skill.