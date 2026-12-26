# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating service failure, customer impact, deadlines, sender role, and urgency requests in a prioritized order.

## Possible Strategies
1. **Stage 1 (Critical Failure):** Check if the email reports a service failure (a), business impact (b), and a deadline (d). If all three are true, assign **P0**.
2. **Stage 2 (Executive/Deadline Urgency):** If Stage 1 fails, check if the sender is an executive (e) or a deadline (d) is stated. If true, assign **P1**.
3. **Stage 3 (Urgent Request/Workaround):** If Stages 1 and 2 fail, check if the sender explicitly requests urgent action (f) or no workaround is available (c). If true, assign **P2**.
4. **Default (P3):** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-logic:** Provides abstract framework for mapping email content to priority conditions.
- **MX-mx10-h04:** Highlights importance of deadline and workaround availability in priority determination.
- **MX-mx10-h02:** Emphasizes urgency requests and executive sender roles.
- **MX-mx10-h06:** Reinforces service failure and workaround checks.
- **MX-mx10-h19:** Focuses on customer impact and service status verification.
- **MX-mx10-h13:** Demonstrates priority assignment based on confirmed service issues.

## Execution Checklist
1. **Identify service failure (a):** Check if the email reports a service failure.
2. **Check business impact (b):** Determine if the customer's work is affected.
3. **Verify deadline (d):** Confirm if a deadline is stated.
4. **Assess sender role (e):** Check if the sender is an executive.
5. **Evaluate urgency request (f):** Determine if the sender explicitly asks for urgent action.
6. **Check workaround availability (c):** Confirm if no workaround is available.
7. **Apply condition hierarchy:**
   - If (a AND b AND d) → **P0**
   - Else if (e OR d) → **P1**
   - Else if (f OR c) → **P2**
   - Else → **P3**

## Cautions
- **Condition Order Matters:** Lower priority conditions must not override earlier conditions.
- **Deadline Handling:** A deadline (d) alone can trigger P1 or P0 depending on context.
- **Urgency Overrides:** Explicit urgency (f) or no workaround (c) only apply if higher-stage conditions are false.
- **No Conflicts:** The evaluation assumes mutually exclusive condition triggers based on the task's explicit rules.

Current observations and environment feedback always override this skill.