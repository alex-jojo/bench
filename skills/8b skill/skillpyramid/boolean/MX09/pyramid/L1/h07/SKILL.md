---
name: mx09-h07
description: |
  Determine priority based on business impact, deadlines, and executive/service failure checks
---

# Priority Determination for Business Impact and Deadlines

## Purpose
Assign priority levels based on business impact, deadlines, and executive/service failure conditions.

## When to Use
- Emails with business impact (b) and stated deadlines (d)
- Emails requiring urgent action (f) when not overridden by higher-priority conditions

## Inputs / Expected Context
- Email content indicating business impact (b)
- Stated deadlines (d)
- Sender role (e)
- Service failure reports (a)
- Explicit urgent requests (f)

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0 trigger]
   - If executive sender (e) or service failure (a) is detected, assign **P0**
2. If no P0 trigger, check if business impact (b) and deadline (d) are both true:
   - If true, assign **P1**
3. If no P0 or P1 trigger, evaluate urgent requests (f) or other conditions

## Verification
- Confirm P0 assignment when executive sender (e) or service failure (a) is detected
- Verify P1 assignment when both business impact (b) and deadline (d) are true
- Ensure lower-priority conditions are evaluated only when higher-priority conditions are false

## Constraints / Guardrails
- P0 takes precedence over all other conditions
- Deadline (d) and urgent request (f) only influence priority when higher-priority conditions are false
- Does not override explicit P0 triggers from executive/service failure

## Output
- **P0** when executive sender (e) or service failure (a) is detected
- **P1** when business impact (b) and deadline (d) are both true
- Default priority for other cases
