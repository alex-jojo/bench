---
name: MX-mx11-h17
description: |
  Determines email priority based on service failure, customer impact, workaround, deadline, executive sender, and urgent request with delegated executive urgency override logic
---

# Email Priority Determination

## Purpose
Assigns priority (P0-P3) to emails based on specific conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request, including delegation to executive urgency override logic.

## When to Use
- Emails requiring urgent attention based on organizational policy
- Emails with service failure, customer impact, or no workaround
- Emails with explicit deadlines or urgent requests from executives
- Emails with executive sender and urgent request when no other conditions apply

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer affected)
- c: boolean (no workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e: true and f: true and a: false and b: false and c: false and d: false | provides: P2 override]
2. If a, b, or c is true, set priority to P0
3. If d is true, set priority to P0
4. Otherwise, set priority to P3

## Verification
- Confirm a, b, c, d, e, f values
- Validate priority assignments against organizational policy
- Ensure reuse reference to executive-urgent-priority-override is correctly triggered
- Verify override logic only applies when e: true, f: true, and a, b, c, d: false

## Constraints / Guardrails
- Executive urgency override only applies when a, b, c, d are false and e, f are true
- Preserves original priority rules for other scenarios
- Does not override other priority conditions when override logic is not triggered

## Output
Priority level (P0-P3) based on email content and organizational policy
