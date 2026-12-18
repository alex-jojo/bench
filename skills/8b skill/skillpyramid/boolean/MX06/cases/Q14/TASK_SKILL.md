# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, deadlines, executive senders, or urgent requests using a structured evaluation order.

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0**.
2. **Check for customer impact with no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for deadline, executive sender, or urgent request (d OR e OR f):** If any of these conditions are met, assign **P1** (deadline), **P2** (executive sender), or **P0** (urgent request).
4. **Default:** If none of the conditions are met, assign **P3**.

## Retrieved Lessons
- **priority-assignment-service-failure:** Use (a OR b AND c) for P0.
- **service-failure-p0:** Prioritize P0 for explicit service failure (a).
- **mx-mx06-h04:** Assign P0 for customer impact (b) with no workaround (c).
- **mx-mx06-h07:** Consider executive sender (e) or urgent request (f) for P0/P2.
- **mx-mx06-h13:** Use (a OR b AND c) for P0, (f) for P0, or (d AND e) for P0.

## Execution Checklist
1. **Identify service failure (a):** Check if the email explicitly mentions a service failure. If true, assign **P0**.
2. **Check for customer impact (b) and no workaround (c):** If both are true, assign **P0**.
3. **Evaluate deadline (d), executive sender (e), or urgent request (f):** 
   - If a deadline (d) is mentioned, assign **P1**.
   - If the sender is an executive (e), assign **P2**.
   - If an urgent request (f) is explicitly stated, assign **P0**.
4. **Default to P3:** If none of the above conditions are met, assign **P3**.

## Cautions
- **Condition order matters:** Evaluate conditions in sequence; earlier conditions override later ones.
- **Avoid overruling:** Do not assign P0 unless a service failure (a) or (b AND c) is explicitly met.
- **Default to P3:** Only assign P3 if all conditions (a, b, c, d, e, f) are false.

Current observations and environment feedback always override this skill.