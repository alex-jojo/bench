# Email Priority Evaluation Hierarchical System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of conditions: service failure, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in sequence:
1. Check if **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true → Assign **P0**
2. If **f (explicit urgency)** and **d (deadline)** are both true, or **b (business impact)** and **d (deadline)** are both true → Assign **P1**
3. If **e (executive sender)** is true or **d (deadline)** is true → Assign **P2**
4. Default to **P3** if none apply

## Retrieved Lessons
- From `hierarchical-email-priority-evaluation-pattern`: Conditions must be evaluated in strict order (P0 > P1 > P2 > P3), with higher-priority conditions overriding lower ones.
- From `MX-mx08-h06`: Emails with **f (urgent request)** and **d (deadline)** should be prioritized as **P0** or **P1**, even if a workaround exists.
- From `MX-mx08-h18`: If **b (customer impact)** and **c (no workaround)** are true, prioritize **P0** even without a deadline or urgent request.

## Execution Checklist
1. **Identify service failure (a):** Check if the email reports a service failure.
2. **Check business impact (b) and workaround status (c):** Confirm if the customer's work is blocked and no workaround is available.
3. **Verify deadline (d):** Look for any stated deadline in the email.
4. **Check for explicit urgency (f):** Determine if the sender explicitly requests urgent or immediate action.
5. **Confirm sender role (e):** Verify if the sender is an executive.
6. **Apply priority rules:**
   - If **a**, **b**, and **c** are all true → **P0**
   - If **(f AND d)** or **(b AND d)** → **P1**
   - If **e** or **d** (and no higher conditions apply) → **P2**
   - Default to **P3**

## Cautions
- Always evaluate conditions in the strict sequence: **P0 > P1 > P2 > P3**.
- **P0** requires all three conditions (a, b, c) to be true. A deadline or executive sender alone does not trigger **P0**.
- **P1** requires either **(f AND d)** or **(b AND d)**. A deadline alone is not sufficient for **P1** unless paired with business impact or urgency.
- **P2** is only assigned if **P0** and **P1** conditions are false, and **e** or **d** is true.
- **P3** is the default only when none of the above conditions are met.

Current observations and environment feedback always override this skill.