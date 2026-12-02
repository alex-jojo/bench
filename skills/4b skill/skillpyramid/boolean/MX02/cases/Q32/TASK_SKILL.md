# Email Priority Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
1. Check if condition **a** (service failure) is true. If yes, assign **P0**.
2. If **a** is false, check if **b** (customer's business is affected) and **c** (no workaround) are both true. If yes, assign **P1**.
3. If neither **a** nor **b AND c** are true, check if **d** (deadline), **e** (executive), or **f** (urgent request) is true. If any are true, assign **P2**.
4. If none of the above conditions are true, assign **P3**.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are checked in strict order (a → b AND c → d, e, f → default).
- **MX-mx02-h08**: Delegates to a shared atomic capability for condition-based priority assignment.

## Execution Checklist
- **Check condition a**: Is the email reporting a service failure? (False in this case)
- **Check condition b AND c**: Is the customer's business affected and is there no workaround? (False, since a workaround is available)
- **Check condition d, e, or f**: Is there a deadline, is the sender an executive, or is there an explicit urgent request? (True for deadline and urgent request)
- **Assign priority**: Since **d** is true, assign **P2**.

## Cautions
- Conditions must be evaluated in the specified order (a → b AND c → d, e, f → default).
- The default (P3) applies only when none of the conditions are true.
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- Current observations and environment feedback always override this skill.