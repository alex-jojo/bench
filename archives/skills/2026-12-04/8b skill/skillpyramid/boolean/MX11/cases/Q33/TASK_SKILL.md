# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on predefined conditions related to service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

## Possible Strategies
1. **Check Urgent Request (f)**: If the sender explicitly requests urgent action (e.g., "act immediately"), assign **P0**.
2. **Check Deadline (d) and Executive Sender (e)**: If a deadline is stated and the sender is an executive, assign **P1**.
3. **Check Business Impact (b) or No Workaround (c)**: If the customer's business is affected or no workaround exists, assign **P2**.
4. **Default (P3)**: If none of the above apply, assign **P3**.

## Retrieved Lessons
- **Urgent Requests (f)**: Explicit requests for immediate action (e.g., "Please act immediately") trigger **P0**.
- **Deadline and Executive Sender (d AND e)**: A stated deadline combined with an executive sender elevates priority to **P1**.
- **Business Impact or No Workaround (b OR c)**: If the customer's work is blocked or no workaround exists, assign **P2**.
- **Default (P3)**: Emails without urgent requests, deadlines, or business impact are classified as **P3**.

## Execution Checklist
- **Check for urgent request (f)**: Look for phrases like "urgent," "immediate action," or "act now."
- **Check for deadline (d) and executive sender (e)**: Identify stated deadlines and confirm the sender's role.
- **Check for business impact (b) or no workaround (c)**: Verify if the customer's work is blocked or no workaround is available.
- **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Ambiguous language (e.g., "soon" instead of "immediately") may lead to misclassification.
- Ensure deadlines are explicitly stated; implied timelines do not count.
- Executive senders (e) are prioritized only when combined with urgent requests or deadlines.
- Always verify the presence of all six facts (a-f) in the email content before applying conditions.

Current observations and environment feedback always override this skill.