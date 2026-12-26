# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, urgency, and other factors.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign **P0**.
2. **Check for customer impact (b) and no workaround (c)**: If both true, assign **P1**.
3. **Check for deadline (d), executive sender (e), or urgent request (f)**: If any true, assign **P2**.
4. **Default**: If all conditions fail, assign **P3**.

## Retrieved Lessons
- **Service failure (a)** always triggers **P0** (MX-mx10-h06).
- **Customer impact (b) + no workaround (c)** triggers **P1** (MX-mx10-h03).
- **Deadline (d), executive (e), or urgent request (f)** triggers **P2** (MX-mx10-h02).
- **Default (P3)** applies if all conditions fail (MX-mx10-h09).

## Execution Checklist
1. **Check if service failure (a) is true**: 
   - Look for explicit statements like "service has failed" or "system downtime".
   - If true, assign **P0** and stop evaluation.
2. **Check if customer's business is affected (b) and no workaround (c)**:
   - Confirm "customer work blocked" or "business disruption".
   - Verify "no workaround available" or "no alternative solution".
   - If both true, assign **P1** and stop evaluation.
3. **Check if deadline (d), executive sender (e), or urgent request (f)**:
   - Identify stated deadlines (e.g., "must be completed by 09:00").
   - Check if sender is an executive (e.g., "Chief Operating Officer").
   - Look for explicit urgency (e.g., "act immediately", "urgent").
   - If any true, assign **P2** and stop evaluation.
4. **Default to P3** if all conditions fail.

## Cautions
- **Service failure (a)** overrides all other conditions.
- **Deadline (d) and urgent request (f)** are secondary to service failure.
- Ensure accurate interpretation of "no workaround" and "customer impact".
- Avoid assumptions about external factors (e.g., system logs).

Current observations and environment feedback always override this skill.