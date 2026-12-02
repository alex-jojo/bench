---
name: MX-mx11-h13
description: |
  Prioritizes emails based on executive sender urgency and overrides default rules when specific conditions are met, using executive-urgent-priority-override for edge cases.
---

# MX-mx11-h13

## Purpose
Prioritizes emails based on executive sender urgency and overrides default rules when specific conditions are met, using executive-urgent-priority-override for edge cases.

## When to Use
- Sender is executive (e: true)
- Explicit urgent request (f: true)
- No service failure (a: false)
- No customer impact (b: false)
- No workaround (c: false)
- No deadline (d: false)

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f and a, b, c, d are false | provides: P2]
2. If the above is not met, check if f or b is true → set priority to P0/P1
3. If c is true and f is false → set priority to P2
4. Otherwise, default to P3

## Verification
- Confirm e and f are true
- Validate a, b, c, d are false for executive-urgent-priority-override
- Ensure priority is P2 when conditions are met
- Verify P0/P1, P2, or P3 is applied based on workflow steps

## Constraints / Guardrails
- Only applies when a, b, c, d are false for executive-urgent-priority-override
- Does not override other priority conditions
- Preserves original priority rules for other scenarios
- Ensures reuse reference is only triggered when conditions are explicitly met

## Output
P0/P1 (high/medium urgency) when f or b is true, P2 (medium urgency) when c is true and f is false, or P3 (low urgency) when none of the above apply
