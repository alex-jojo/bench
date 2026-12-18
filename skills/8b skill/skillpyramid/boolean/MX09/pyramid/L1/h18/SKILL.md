---
name: mx-mx09-h18
description: |
  Prioritize emails based on conditions, with executive sender or service failure triggering P0 via reuse.
---

# Email Priority Determination

## Purpose
Determine email priority using a structured evaluation of conditions, with executive sender or service failure triggering P0 priority.

## When to Use
- Emails requiring priority classification based on organizational policies
- Situations where service failures or executive communication need immediate attention

## Inputs / Expected Context
- Email content indicating service failure (a)
- Sender role (e)
- Customer business impact (b)
- Deadline (d)
- Workaround availability (c)
- Urgent request (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: (e OR a) | provides: P0]
2. If the above returns P0, assign **P0**.
3. Else, evaluate condition 2: (b OR d). If true, assign **P1**.
4. Else, evaluate condition 3: (c OR e OR f). If true, assign **P0**.
5. Else, use default priority **P3**.

## Verification
- Confirm (e OR a) in the email content for P0 assignment.
- Validate that condition 2 (b OR d) correctly triggers P1 when applicable.
- Ensure condition 3 (c OR e OR f) properly overrides lower priorities when true.
- Confirm default P3 is used when no conditions apply.

## Constraints / Guardrails
- Reuse reference for (e OR a) takes precedence over other conditions.
- Maintains original condition ordering for consistency with organizational policies.
- Preserves the original logic for condition 2 and 3 while adding the new trigger.

## Output
- **P0** if sender is executive (e) or service failure (a) is reported.
- **P1** if customer business is affected (b) or deadline (d) is present.
- **P0** if workaround unavailable (c) or urgent request (f) is present.
- **P3** as default when none of the above conditions apply.
