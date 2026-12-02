# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, evaluate if the customer's business is affected (b) and there's no workaround (c), or a deadline is stated (d). If true, assign P1.
3. If not, check if the sender is an executive (e) or there's an explicit urgent request (f). If true, assign P2.
4. Default to P3 if none of the conditions apply.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Check conditions in strict order (a → (b AND c) OR d → e OR f → default).
- **MX-mx02-h06**: Delegates condition evaluation to standardized atomic processes.
- **MX-mx02-h19**: Uses condition-based prioritization with strict evaluation order.

## Execution Checklist
1. **Check Condition a (Service Failure)**:
   - The email reports a service failure? **Yes** (e.g., "internal processing service has failed").
   - Assign **P0** and finalize.

2. **Check Condition b AND c (Customer Affected + No Workaround)**:
   - If a is false, check if customer's business is affected (b) and no workaround is available (c).
   - In this email: **b = true**, **c = true** → Assign **P1**.

3. **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**:
   - If a and (b AND c) are false, check if a deadline is stated (d), sender is executive (e), or urgent request (f).
   - In this email: **e = true** (sender is CEO), **f = true** (explicit urgent request).
   - However, **a is true**, so this step is skipped.

4. **Default (P3)**:
   - If none of the above conditions are true, assign **P3**.

## Cautions
- Conditions must be evaluated in the specified order (a → (b AND c) OR d → e OR f → default).
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- Current observations and environment feedback always override this skill.
- Ensure strict adherence to the condition sequence to avoid misclassification.