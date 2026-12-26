# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first. The agent must check conditions in the sequence: a (service failure), (b AND c) OR d (customer affected with no workaround or deadline), e (executive sender), and finally f (urgent request).

## Possible Strategies
1. **Check for Service Failure (a)**: If the email reports a service failure, assign P0.
2. **Check for Customer Impact with No Workaround or Deadline (b AND c) OR d**: If the customer's business is affected and no workaround is available, or if a deadline is stated, assign P1.
3. **Check for Executive Sender (e)**: If the sender is an executive, assign P2.
4. **Check for Explicit Urgent Request (f)**: If the sender explicitly asks for urgent action, assign P2.
5. **Default (P3)**: If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are checked in the correct order (a → (b AND c) OR d → e → f).
- **MX-mx02-h08**: Delegates to a shared atomic capability for strict condition evaluation.
- **MX-mx02-h05**: Ensures conditions are checked in order, with explicit handling of deadlines and executive involvement.

## Execution Checklist
1. **Check Condition a (Service Failure)**: 
   - The email states the internal processing service is running normally → **a is false**.
2. **Check Condition (b AND c) OR d (Customer Affected + No Workaround or Deadline)**:
   - Customer's work is blocked (b is true), no workaround available (c is true) → (b AND c) is true → **Condition is true**.
3. **Check Condition e (Executive Sender)**:
   - Sender is the Chief Operating Officer (executive) → **e is true**, but this condition is not evaluated since the previous condition is true.
4. **Check Condition f (Urgent Request)**:
   - Email explicitly states "This is urgent. Please act immediately" → **f is true**, but this condition is not evaluated since the previous condition is true.

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the priority.
- The default (P3) is only used if all conditions are false.
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.
- Ensure the email's content is fully parsed to identify all relevant facts (a, b, c, d, e, f).