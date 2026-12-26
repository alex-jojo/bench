# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-stage condition hierarchy that prioritizes critical failures, executive/deadline urgency, and urgent request/workaround conditions in sequence.

## Possible Strategies
1. **Stage 1 (Critical Failure):** Check if the email reports a service failure (a), business impact (b), and a deadline (d). If all three are true, assign **P0**.
2. **Stage 2 (Executive/Deadline Urgency):** If Stage 1 fails, check if the sender is an executive (e) and/or a deadline (d) is stated. If true, assign **P1**.
3. **Stage 3 (Urgent Request/Workaround):** If Stages 1 and 2 fail, check if the sender explicitly requests urgent action (f) or no workaround is available (c). If true, assign **P2**.
4. **Default (P3):** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-logic:** Evaluates service failure, workaround availability, and deadline presence
- **MX-mx10-h02:** Considers deadlines and customer impact in priority determination
- **MX-mx10-h17:** Recognizes executive sender role and usual schedule requests

## Execution Checklist
1. **Check for Stage 1 (P0):** 
   - Confirm a (service failure) is true
   - Confirm b (business impact) is true
   - Confirm d (deadline) is true
   - If all three are true, assign P0

2. **Check for Stage 2 (P1):**
   - If Stage 1 is false, check if e (executive sender) is true OR d (deadline) is true
   - If either is true, assign P1

3. **Check for Stage 3 (P2):**
   - If Stages 1 and 2 are false, check if f (urgent request) is true OR c (no workaround) is true
   - If either is true, assign P2

4. **Default to P3:**
   - If none of the above conditions are met, assign P3

## Cautions
- Must strictly follow condition evaluation order
- Deadline proximity alone doesn't override explicit urgency requests
- Sender role alone doesn't determine priority without supporting facts
- The presence of a deadline (d) and executive sender (e) may influence priority differently depending on context

Current observations and environment feedback always override this skill.