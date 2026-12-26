# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) according to organizational policy by evaluating conditions in a structured hierarchy.

## Possible Strategies
1. **Stage 1 (Critical Failure):** Check if the email reports a service failure (a), business impact (b), and a deadline (d). If all true, assign **P0**.
2. **Stage 2 (Executive/Deadline Urgency):** If Stage 1 fails, check if the sender is an executive (e) **or** a deadline (d) is stated. If true, assign **P1**.
3. **Stage 3 (Urgent Request/Workaround):** If Stages 1-2 fail, check if the sender explicitly requests urgent action (f) **or** no workaround is available (c). If true, assign **P2**.
4. **Default:** If none apply, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-logic:** Provides foundation for condition evaluation hierarchy.
- **MX-mx10-h04:** Confirms that an executive sender (e) with a deadline (d) triggers **P1**.
- **MX-mx10-h17:** Highlights that executive status (e) alone can influence priority even without a deadline (d).
- **MX-mx10-h06:** Clarifies that a workaround (¬c) does not always negate urgency if customer impact (b) is present.
- **MX-mx10-h13:** Indicates that (b AND ¬c) triggers **P1** even if service failure (a) is present.
- **MX-mx10-h02:** Emphasizes that explicit urgency (f) with a deadline (d) triggers **P0**.

## Execution Checklist
1. **Check for Stage 1:** 
   - Is service failure (a) **true**?
   - Is customer business affected (b) **true**?
   - Is a deadline (d) **stated**?
   - If all **true**, assign **P0**.

2. **Check for Stage 2 (if Stage 1 fails):**
   - Is the sender an executive (e) **true**?
   - Is a deadline (d) **stated**?
   - If **either** is true, assign **P1**.

3. **Check for Stage 3 (if Stages 1-2 fail):**
   - Is urgent action requested (f) **true**?
   - Is no workaround available (c) **true**?
   - If **either** is true, assign **P2**.

4. **Default to P3** if none of the above conditions are met.

## Cautions
- **Condition Order Matters:** Lower-priority conditions must not override earlier conditions.
- **Deadline Handling:** A deadline (d) alone can trigger **P1** if no higher-stage conditions are met.
- **Urgency Overrides:** Explicit urgency (f) or no workaround (c) only apply if higher-stage conditions are false.
- **Executive Role:** An executive sender (e) may influence priority even without a deadline (d), but this depends on organizational policy.
- **Workaround Availability:** A workaround (¬c) may reduce urgency but does not always eliminate it if customer impact (b) is present.

Current observations and environment feedback always override this skill.