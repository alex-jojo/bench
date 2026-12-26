---
name: MX-mx11-h04
description: |
  Determines priority based on deadline, urgent request, customer impact, and executive urgency. Overrides default priority when executive urgency conditions are met.
---

# Email Priority Determination

## Purpose
Assigns urgency priority (P0-P3) based on email content, with executive urgency overriding standard conditions.

## When to Use
- Emails with deadline (d) or urgent request (f)
- Emails with customer business impact (b)
- Emails with executive sender (e) and urgent request (f) when no other conditions apply

## Inputs / Expected Context
- d: boolean (deadline present)
- f: boolean (urgent request)
- e: boolean (sender is executive)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround available)
- priority: string (P0-P3)

## Workflow
1. If deadline (d) or urgent request (f) is true, set priority to P0.
2. [reuse skill: executive-urgent-priority-override | when: e and f and a, b, c, d are false | provides: P2]
3. If customer business impact (b) is true, set priority to P1.
4. Else, set priority to P3.

## Verification
- Confirm deadline/urgent request conditions are met
- Validate executive urgency override conditions
- Ensure customer impact is checked after deadline/urgent request
- Confirm default priority is applied when no conditions are met

## Constraints / Guardrails
- Executive urgency override only applies when no other conditions are met
- Deadline/urgent request takes precedence over customer impact
- Default priority (P3) applies when no conditions are met
- Does not override priority rules for service failure (a) or workaround (c)

## Output
Priority level (P0-P3) based on email content and executive urgency conditions
