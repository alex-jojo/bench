# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected and no workaround is available (b AND c), or if a deadline is stated (d). If true, assign P1.
3. If not, check if the sender is an executive (e) or if there is an explicit urgent request (f). If true, assign P2.
4. If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Follow the strict order of conditions (a → (b AND c) OR d → e OR f) to determine priority.
- **MX-mx02-h06**: Ensure conditions are evaluated in the specified order to avoid overwriting higher-priority conditions.
- **MX-mx02-h19**: Delegate to a standardized atomic process for condition-based prioritization.

## Execution Checklist
- **Check Condition a (Service Failure)**: Is the email reporting a service failure? If yes, assign P0.
- **Check Condition b AND c (Customer Affected + No Workaround)**: Is the customer's business affected and is there no workaround? If yes, assign P1.
- **Check Condition d (Deadline Stated)**: Is a deadline stated? If yes, assign P1.
- **Check Condition e (Executive Sender)**: Is the sender an executive? If yes, assign P2.
- **Check Condition f (Urgent Request)**: Does the sender explicitly ask for urgent or immediate action? If yes, assign P2.
- **Default (P3)**: If none of the above conditions are true, assign P3.

## Cautions
- Ensure conditions are evaluated in strict order (a → (b AND c) OR d → e OR f).
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- The default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.