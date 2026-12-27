---
name: MX-mx08-priority-determination
description: |
  Determines email priority based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests.
---

# Priority Determination Based on Service Failure, Customer Impact, Workaround Availability, Deadlines, Executive Status, and Urgent Requests

## Purpose
Evaluates email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## When to Use
- Emails requiring urgent action
- Emails with service disruptions
- Emails affecting customer operations
- Emails with deadlines or executive involvement

## Inputs / Expected Context
- Service failure (a)
- Customer business impact (b)
- No workaround available (c)
- Deadline (d)
- Executive sender (e)
- Urgent request (f)

## Workflow
1. **Condition 1 (a OR d)**: If service failure (a) or deadline (d) is true, assign **P0**.
2. **Condition 2 (b OR e)**: If customer impact (b) or executive sender (e) is true, assign **P1**.
3. **Condition 3 (c OR f)**: If no workaround (c) or urgent request (f) is true, assign **P2**.
4. **Default**: If none of the above conditions are met, assign **P3**.

## Verification
- Confirm priority matches the first true condition in the hierarchy.
- Validate that all six facts (a-f) are evaluated exactly once across the three conditions.

## Constraints / Guardrails
- Conditions are evaluated in strict order (1 → 2 → 3).
- Deadlines (d) and executive status (e) are not prioritized over service failures (a).
- Urgent requests (f) override other conditions only if explicitly stated in the email.

## Output
- **P0**: Immediate action required (service failure or deadline).
- **P1**: High priority (customer impact or executive involvement).
- **P2**: Moderate priority (no workaround or urgent request).
- **P3**: Low priority (no critical conditions met).
