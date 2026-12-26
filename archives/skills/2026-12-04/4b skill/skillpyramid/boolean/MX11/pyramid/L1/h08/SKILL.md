---
name: MX-mx11-h08
description: |
  Determines email priority based on service failure, customer impact, workaround availability, deadlines, and executive urgency, with reuse of executive urgency override logic
---

# MX-mx11-h08: Email Priority Determination

## Purpose
Assigns priority to emails based on predefined conditions, with special handling for executive urgency overrides through skill reuse

## When to Use
- When evaluating email priority according to organizational policies
- When an email contains specific conditions (service failure, customer impact, workaround, deadline, executive sender, urgent request)
- When needing to apply priority rules with executive urgency overrides

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. Check if a is true (service failure) → set priority to P0
2. Else if b is true (customer impact) → set priority to P0
3. Else if c is true (no workaround) → set priority to P2
4. Else if d is true (deadline) → set priority to P0
5. Else if e and f are true (executive sender and urgent request) → [reuse skill: executive-urgent-priority-override | when: e and f true with a, b, c, d false | provides: P2 override]
6. Else follow default priority rules (P1 if no conditions met)

## Verification
- Confirm a, b, c, d, e, f values match the email's content
- Validate that conditions are evaluated in order of priority
- Ensure executive-urgent-priority-override is used when e and f are true with no other conditions
- Verify the reuse reference correctly applies the override logic

## Constraints / Guardrails
- Only applies when a, b, c, d are all false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios
- Assumes all conditions are mutually exclusive

## Output
Priority level (P0, P1, P2, or P3) based on email content and organizational policies
