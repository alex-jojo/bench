# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b) and no workaround is available (c). If both are true, assign P1.
3. If not, check if a deadline is stated (d), sender is an executive (e), or there is an explicit urgent request (f). If any are true, assign P2.
4. If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are evaluated in the strict order (a → b AND c → d, e, f → default).
- **MX-mx02-h08**: Delegates to the standardized evaluation sequence for condition-based priority assignment.

## Execution Checklist
- **Check Condition a (Service Failure)**: The email reports a service failure (yes). Assign **P0**.
- **Check Condition b AND c (Customer Affected + No Workaround)**: Customer's business is unaffected (b is false). Skip.
- **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**: Deadline is stated (d is true), sender is an executive (e is true), and urgent request is made (f is true). However, since condition a is already true, these are not evaluated.
- **Default (P3)**: Not applicable as condition a is true.

## Cautions
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- Current observations and environment feedback always override this skill.