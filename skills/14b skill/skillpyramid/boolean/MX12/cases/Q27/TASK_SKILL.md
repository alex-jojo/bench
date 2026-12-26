# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency (P0-P3) using a strict hierarchical evaluation of service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check if service failure (a), customer impact (b), and no workaround (c) are all true → assign P0
2. If not, check if deadline (d) and executive sender (e) are both true → assign P1
3. If not, check if urgent action request (f) is true → assign P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- From *email-priority-determination-via-condition-hierarchy*: Conditions must be evaluated in strict sequence (a → b → c → d → e → f). A service failure combined with customer impact and no workaround (a AND b AND c) triggers P0.
- From *MX-mx12-h14*: A deadline (d) and executive sender (e) do not independently trigger P0 without service failure (a). This case confirms that (a AND b AND c) is the highest priority condition.
- From *MX-mx12-h04*: Deadlines (d) alone may justify P2, but only when lower-priority conditions (a, b, c) are not met.

## Execution Checklist
1. **Check for P0**: Confirm the email explicitly states:
   - Service failure (a) 
   - Customer business impact (b)
   - No workaround available (c)
   If all three are true → assign P0

2. **Check for P1**: If P0 conditions not met, check:
   - Deadline stated (d)
   - Sender is an executive (e)
   If both are true → assign P1

3. **Check for P2**: If P0/P1 conditions not met, check:
   - Sender explicitly requests urgent/immediate action (f)
   If true → assign P2

4. **Default to P3**: If none of the above conditions are met → assign P3

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f). Higher-priority conditions override lower ones.
- A deadline (d) or executive sender (e) alone cannot override service failure (a) + impact (b) + no workaround (c).
- The sender requesting "usual schedule" explicitly makes f false, even if a deadline is near.
- Ensure all six facts (a-f) are uniquely distributed across the three conditions as per policy.

Current observations and environment feedback always override this skill.