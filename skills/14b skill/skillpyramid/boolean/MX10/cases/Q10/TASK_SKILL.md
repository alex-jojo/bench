# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate the priority of an email based on a three-stage condition hierarchy that determines urgency levels (P0 to P3) by checking for critical failure conditions, executive/deadline urgency, and urgent request/workaround conditions in sequence.

## Possible Strategies
1. **Stage 1 (Critical Failure):** Check if the email reports a service failure (a), business impact (b), and a deadline (d). If all three are true, assign **P0**.
2. **Stage 2 (Executive/Deadline Urgency):** If Stage 1 fails, check if the sender is an executive (e) and/or a deadline (d) is stated. If true, assign **P1**.
3. **Stage 3 (Urgent Request/Workaround):** If Stages 1 and 2 fail, check if the sender explicitly requests urgent action (f) or no workaround is available (c). If true, assign **P2**.
4. **Default (P3):** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-logic:** Provides foundation for condition evaluation and priority mapping.
- **MX-mx10-h04:** Emphasizes importance of workaround availability and customer impact assessment.
- **MX-mx10-h02:** Highlights urgency indicators and executive sender role.

## Execution Checklist
1. **Parse Email Content:** Identify if the email contains service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).
2. **Stage 1 Check:** Confirm if a (service failure), b (business impact), and d (deadline) are all true. If yes, assign **P0**.
3. **Stage 2 Check:** If Stage 1 fails, check if e (executive sender) is true or d (deadline) is stated. If either is true, assign **P1**.
4. **Stage 3 Check:** If Stages 1 and 2 fail, check if f (urgent request) is true or c (no workaround) is true. If either is true, assign **P2**.
5. **Default Assignment:** If none of the above conditions are met, assign **P3**.

## Cautions
- **Condition Order Matters:** Lower priority conditions must not override earlier conditions.
- **Deadline Handling:** A deadline (d) alone can trigger P1 or P0 depending on context.
- **Urgency Overrides:** Explicit urgency (f) or no workaround (c) only apply if higher-stage conditions are false.
- **No Conflicts:** The evaluation assumes mutually exclusive condition triggers based on the task's explicit rules.

Current observations and environment feedback always override this skill.