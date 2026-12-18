---
name: mx-mx09-h16
description: |
  Determine email priority using executive sender or service failure check from shared skill, then evaluate other conditions
---

# Email Priority Determination with Executive/Service Failure Check

## Purpose
Determine email priority by first checking for executive sender (e) or service failure (a) to trigger P0, then evaluating other conditions using a shared atomic skill.

## When to Use
- When assessing email priority with potential executive involvement or service issues
- When standard priority rules (b, c, d, f) may apply after initial checks

## Inputs / Expected Context
- Sender role (e)
- Email content indicating service failure (a)
- Customer business impact (b)
- Workaround availability (c)
- Deadline information (d)
- Urgent request indicators (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
   - If executive sender (e) or service failure (a) is detected, assign **P0** immediately
2. If no P0 trigger from step 1:
   - Check if customer's business is affected (b). If true, proceed to step 3
   - Check if no workaround is available (c). If true, proceed to step 4
   - Check if deadline (d) or urgent request (f) is present. If true, proceed to step 5
3. If business impact (b) is true but no deadline/urgent request: Assign **P2**
4. If no workaround (c) is available but no deadline/urgent request: Assign **P2**
5. If deadline (d) or urgent request (f) is present: Assign **P1**
6. If none of the above: Assign **P3** as default

## Verification
- Confirm executive status (e) or service failure (a) in email content
- Validate that P0 is assigned for executive/service failure cases
- Ensure other conditions (b, c, d, f) are evaluated in correct order when P0 is not triggered

## Constraints / Guardrails
- Executive/service failure check (e/a) takes precedence over all other conditions
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true
- Maintains original priority logic for non-P0 cases

## Output
- **P0** if sender is executive (e) or service failure (a) is reported
- **P1** if deadline (d) or urgent request (f) is present
- **P2** if business impact (b) or no workaround (c) is true
- **P3** as default when none of the above conditions apply
