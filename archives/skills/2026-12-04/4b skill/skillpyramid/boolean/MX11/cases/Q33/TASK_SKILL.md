# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on organizational policy, evaluating conditions related to service failure, customer impact, workaround availability, deadline, executive sender, and urgent request in a specific order.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if the customer's business is affected (b). If true, assign P0.
3. If not, check if no workaround is available (c). If true, assign P2.
4. If not, check if a deadline is stated (d). If true, assign P0.
5. If none of the above, check if the sender is an executive (e) and explicitly asks for urgent action (f). If both are true and a-d are false, assign P2.
6. If none of the above, default to P3.

## Retrieved Lessons
- **MX-mx11-h17**: Service failure (a) and customer impact (b) are highest priority triggers.
- **executive-urgent-priority-override**: Overrides only when a-d are false and e/f are true.
- **MX-mx11-h12**: Service failure (a) directly triggers P0.
- **MX-mx11-h19**: No workaround (c) and service failure (a) are highest priority triggers.

## Execution Checklist
- **Check a (service failure)**: The email states the internal processing service has failed. ✅ True.
- **Check b (customer impact)**: The customer has confirmed their work is blocked. ✅ True.
- **Check c (no workaround)**: No workaround is available. ✅ True.
- **Check d (deadline)**: No deadline is stated. ❌ False.
- **Check e (executive sender)**: Sender is COO (executive). ✅ True.
- **Check f (urgent request)**: "This is urgent. Please act immediately." ✅ True.

Since **a** is true, the priority is set to **P0**. Executive urgency (e/f) and other conditions do not override the service failure (a) in this case.

## Cautions
- Conditions must be evaluated in strict order. Service failure (a) takes precedence over other factors.
- Executive urgency (e/f) only overrides when a-d are false. In this case, a is true, so P0 is correct.
- No workaround (c) and service failure (a) are highest priority triggers. However, since a is true, P0 is assigned first.