# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined factual triggers (a-f) and their combinations, ensuring consistency with organizational policy.

## Possible Strategies
Evaluate conditions in sequence:
1. Check for service failure (a) + business impact (b) + no workaround (c) → P0 if all true, P1 if a + b true but c false.
2. Check for deadline (d) + executive sender (e) or urgent request (f) → P1 if d + e/f, P0 if a + d/e/f.
3. Default to P3 if all conditions are false.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Explicit priority mappings and condition evaluation order (a+b+c > d+e+f > P3).
- **MX-mx10-h09**: Sender role and schedule adherence checks; if a, b, and f are false, assign P3.
- **MX-mx10-h01**: When a, b, and c are false, default to P3 regardless of e or f.

## Execution Checklist
1. **Identify service failure status (a)**: Check if the email reports a service failure.
2. **Check business impact (b)**: Determine if the customer's work is blocked.
3. **Verify workaround availability (c)**: Confirm if a workaround exists.
4. **Detect deadline mentions (d)**: Check for any stated deadline.
5. **Confirm sender role (e)**: Identify if the sender is an executive.
6. **Check for urgent action requests (f)**: Determine if the sender explicitly asks for urgent action.

**Priority Evaluation**:
- If **a (service failure)** is true and **b (business impact)** is true:
  - If **c (no workaround)** is true → Assign **P0**.
  - If **c** is false → Assign **P1**.
- If **a** is false, check **d (deadline)**, **e (executive)**, or **f (urgent request)**:
  - If **d** is true and paired with **e** or **f** → Assign **P1**.
  - If **a** is true and paired with **d**, **e**, or **f** → Assign **P0**.
- If all conditions are false → Assign **P3**.

## Cautions
- **Order precedence**: Higher-priority conditions (a+b+c) override lower ones (d+e+f).
- **No standalone urgency**: **f (urgent request)** alone does not trigger **P0/P1** unless paired with **a** or **d**.
- **Default strictness**: **P3** is applied only when all conditions are explicitly false.
- **Sender role (e)**: An executive sender (e) may influence priority when paired with other conditions but does not alone escalate priority.

Current observations and environment feedback always override this skill.