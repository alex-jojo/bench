# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, deadlines, executive sender, or urgent requests.

## Possible Strategies
1. Check if **no workaround is available** (c) → Assign **P0**.
2. If not, check if **deadline** (d) is stated → Assign **P1**.
3. If not, check if **executive sender** (e) or **urgent request** (f) → Assign **P2**.
4. Default to **P3** if none of the above conditions apply.

## Retrieved Lessons
- **Priority-assessment** skill emphasizes that **no workaround (c)** directly triggers **P0**, overriding other conditions.
- **MX-email-priority-check** skills highlight that **executive sender (e)** or **urgent request (f)** trigger **P2**, but only if higher-priority conditions (like c or d) are not met.
- **MX-priority-check** ensures **executive urgency (e/f)** is evaluated after service failure (a) and customer impact (b).

## Execution Checklist
- **Check for no workaround (c):** "There is currently no workaround available for this request" → **True**.
- **If c is true:** Assign **P0** immediately.
- **If c is false:** Check **deadline (d):** "delivery must be completed by 09:00 on November 10" → **True** → Assign **P1**.
- **If d is false:** Check **executive sender (e):** "Chief Operating Officer" → **True** → Assign **P2**.
- **If none are true:** Default to **P3**.

## Cautions
- **No workaround (c)** takes precedence over all other conditions, including service failure (a) and deadlines (d).
- **Deadline (d)** is only relevant if no workaround is available (c) is false.
- **Executive sender (e)** or **urgent request (f)** only trigger **P2** if higher-priority conditions (c or d) are not met.
- **Customer impact (b)** is not explicitly mentioned in this email, so it does not override other conditions.

Current observations and environment feedback always override this skill.