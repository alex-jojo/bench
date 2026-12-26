# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if both (b: customer's business is affected) and (c: no workaround is available) are true. If true, assign P1.
3. If the above are false, check if a deadline is stated (d). If true, assign P2.
4. If all three conditions are false, check if the sender is an executive (e) or explicitly asks for urgent action (f). If either is true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are evaluated in the strict order (a → b AND c → d, e, f → default).
- **MX-mx02-h06**: Delegates to the sequence for standardized processing.
- **MX-mx02-h14**: Uses the sequence to resolve conflicts between service failures, customer impact, and executive involvement.

## Execution Checklist
1. **Check Condition a (Service Failure)**:
   - Does the email report a service failure? (e.g., "internal processing service has failed")
   - If true → Assign **P0** and finalize.

2. **Check Condition b AND c (Customer Affected + No Workaround)**:
   - Is the customer's business affected? (e.g., "work is proceeding normally" → false)
   - Is no workaround available? (e.g., "we have verified that a workaround is available" → false)
   - If both true → Assign **P1** and finalize.

3. **Check Condition d (Deadline Stated)**:
   - Is a deadline explicitly mentioned? (e.g., "delivery date or completion deadline" → false)
   - If true → Assign **P2** and finalize.

4. **Check Condition e (Executive Sender) or f (Urgent Request)**:
   - Is the sender an executive? (e.g., "Project Specialist" → false)
   - Is there an explicit request for urgent action? (e.g., "follow up on the usual schedule" → false)
   - If either true → Assign **P3** and finalize.

5. **Default (P3)**:
   - If none of the above conditions are true → Assign **P3** and finalize.

## Cautions
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).
- The default (P3) applies only when all three conditions (a, b AND c, d) are false.
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- Always prioritize the first true condition in the sequence. Current observations and environment feedback always override this skill.