---
name: MX-mx11-h06
description: |
  Determines email priority based on service failure, deadline, customer impact, and executive urgency overrides
---

# Email Priority Determination

## Purpose
Assigns priority (P0-P3) to emails based on service failure, deadline, customer impact, and executive urgency overrides

## When to Use
- Emails requiring priority classification
- Emails with service failure, deadline, or customer impact
- Emails with executive sender and urgent request

## Inputs / Expected Context
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (no workaround)
- d: boolean (deadline)
- e: boolean (executive sender)
- f: boolean (urgent request)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f are true, and a, b, c, d are false | provides: P2]
2. If a is true, set priority to P0
3. If a is false, check if d is true (deadline) or b is true (customer impact)
   - If d is true, set priority to P0
   - If b is true, set priority to P1
   - If both d and b are false, set priority to P3
4. If a, d, and b are all false, use default priority rules

## Verification
- Confirm e and f are true with a, b, c, d false
- Validate service failure (a) takes precedence
- Ensure deadline (d) and customer impact (b) are evaluated in order
- Verify default priority rules apply when no conditions are met

## Constraints / Guardrails
- Executive override only applies when a, b, c, d are all false
- Service failure (a) always overrides other conditions
- Deadline (d) takes precedence over customer impact (b) when both are true
- Default priority rules (P3) apply when no conditions are met
- Preserves original priority rules for non-executive emails

## Output
Priority level (P0-P3) based on email content and sender characteristics
