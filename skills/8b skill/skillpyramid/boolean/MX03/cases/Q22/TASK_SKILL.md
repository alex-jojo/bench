# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on service failure, customer impact, deadlines, executive senders, and urgent requests using a structured evaluation framework.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If not, evaluate if the customer's business is affected (b) and no workaround exists (c), or if a deadline (d) is stated. If true, assign P1.
3. If neither of the above, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign P2.
4. If all conditions are false, default to P3.

## Retrieved Lessons
- **mx-email-priority-assessment**: Use the shared condition-evaluation-priority skill for consistent priority mapping.
- **mx-mx03-h17**: Override to P1 if both deadline (d) and urgent request (f) are true, but this case does not apply here.
- **condition-evaluation-priority**: Follow the strict evaluation order: a → (b ∧ c) ∨ d → e ∨ f.

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service is running normally → **false**.
- **Evaluate (b ∧ c) ∨ d**: 
  - Customer business is affected (b) → **true**.
  - No workaround available (c) → **true**.
  - Deadline stated (d) → **true** (delivery must be completed by 09:00 on November 10).
  - Condition (b ∧ c) ∨ d is **true** → Assign **P1**.
- **Check e ∨ f**: Sender is an executive (e) → **true**, but since (b ∧ c) ∨ d is already true, this condition is not evaluated.
- **Default to P3**: Not applicable as (b ∧ c) ∨ d is true.

## Cautions
- Assumes the email content accurately reflects service status and business impact.
- Does not account for implicit urgency signals beyond explicit deadlines or requests.
- Prioritizes explicit conditions over inferred urgency.

Current observations and environment feedback always override this skill.