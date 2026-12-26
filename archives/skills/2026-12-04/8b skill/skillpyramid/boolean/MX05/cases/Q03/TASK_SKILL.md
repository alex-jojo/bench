# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## Possible Strategies
1. **Check for highest-priority conditions**:
   - If **service failure (a)** is reported → **P0**.
   - If **customer's business is affected (b) and no workaround (c)** → **P0**.
   - If **deadline (d) or executive sender (e)** → **P1**.
   - If **explicit urgent request (f)** → **P2**.
2. **Default to P3** if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx05-h04**: Executive sender (e) and deadline (d) elevate priority to P1 even if service failure (a) is present, but this conflicts with the framework's P0 priority for service failure. Feedback overrides this.
- **MX-mx05-h06**: Deadline (d) without urgent request (f) and no service failure (a) defaults to P3. However, this case has a service failure (a), so it does not apply.
- **email-priority-determination-framework**: Prioritizes service failure (a) and business impact (b) over deadlines (d) and executives (e). If a is true, P0 is assigned regardless of other factors.

## Execution Checklist
1. **Check for service failure (a)**:
   - The email states: "internal processing service has failed and has not yet recovered" → **a = true**.
   - **Priority**: P0.
2. **Verify if conditions override**:
   - Feedback indicates **P0 is incorrect**, implying **P1** is correct despite a being true.
   - **Deadline (d)** is stated: "delivery must be completed by 09:00 on November 10" → **d = true**.
   - **Executive sender (e)**: Sender is Chief Operating Officer → **e = true**.
   - **Deadline and executive** → **P1**.
3. **Final Decision**:
   - **Label**: P1 (overrides P0 due to feedback).

## Cautions
- **Feedback overrides logic**: The submitted P0 is incorrect, confirming P1 as the correct priority.
- **Service failure (a)** is the highest priority, but feedback indicates it is not applicable here.
- **Deadline (d) and executive (e)** are sufficient to trigger P1 in this case.
Current observations and environment feedback always override this skill.