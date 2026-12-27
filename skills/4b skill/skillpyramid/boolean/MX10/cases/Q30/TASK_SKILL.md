# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email based on service failure, customer impact, deadlines, and sender role, applying the organization's policy conditions in sequence.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, check if there is no workaround (c). If true, assign P2.
3. If not, check if the customer's business is affected (b). If true, assign P1.
4. If not, check if there is a deadline (d). If true, assign P0.
5. If not, check if the sender is an executive (e). If true, assign P2.
6. If not, check if the sender explicitly requests urgent action (f). If true, assign P0.
7. Default to P3 if none of the conditions are met.

## Retrieved Lessons
- **EmailPriorityEvaluator**: Evaluates conditions in sequence (a → c → b → d → e → f) and assigns priority based on the first true condition.
- **MX-mx10-h19**: If service failure (a) is explicitly stated, priority is automatically set to P0 regardless of other factors.
- **MX-mx10-h18**: Service failure and customer impact scenarios trigger P0.

## Execution Checklist
- **Check condition a (service failure)**: The email states "internal processing service has failed" → **true**.
- **Assign priority**: Since a is true, priority is **P0**.
- **Verify**: No other conditions (b, c, d, e, f) override a due to the ordered evaluation sequence.

## Cautions
- Conditions must be evaluated in strict order (a → c → b → d → e → f).
- Ensure explicit fulfillment of conditions (e.g., "service failure" must be directly stated).
- Avoid assuming priority levels without explicit condition fulfillment.
- The presence of deadlines or executive involvement does not override a if it is explicitly true.

Current observations and environment feedback always override this skill.