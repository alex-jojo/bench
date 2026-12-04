# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority labels (P0-P3) to emails based on sequential evaluation of conditions involving service failures, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate three ordered conditions in sequence:
1. **P0 Condition:** Check if service failure (a), business impact (b), and no workaround (c) are all true.
2. **P1 Condition:** If deadline (d) is stated and sender is executive (e), assign P1.
3. **P2 Condition:** If explicit urgency (f) is requested without higher-priority conditions, assign P2.
4. **Default (P3):** If none of the above conditions apply.

## Retrieved Lessons
- From **MX-mx08-h20**: If a (service failure), b (business impact), and c (no workaround) are all true, assign **P0** immediately. This overrides deadlines and sender role.
- From **email-priority-evaluation-framework**: Conditions must be evaluated in sequence (a → b → c → d → e → f), with P0 taking precedence over all other conditions.
- From **MX-mx08-h18**: If b (business impact) and c (no workaround) are true, assign **P1** even if other conditions (a, d, e, f) are false.

## Execution Checklist
1. **Check for P0 Condition**: Confirm if the email contains **a (service failure)**, **b (business impact)**, and **c (no workaround)**. If all true, assign **P0**.
2. **Check for P1 Condition**: If **d (deadline)** is stated and **e (executive sender)** is true, assign **P1**.
3. **Check for P2 Condition**: If **f (urgent request)** is present but higher conditions are false, assign **P2**.
4. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- Always evaluate conditions in the specified order (a → b → c → d → e → f). P0 takes precedence over all other conditions.
- Do not assume sender role beyond explicit statements (e.g., "executive" must be explicitly stated for condition e).
- The presence of a deadline (d) or urgency request (f) does not override P0 if a, b, and c are all true.

Current observations and environment feedback always override this skill.