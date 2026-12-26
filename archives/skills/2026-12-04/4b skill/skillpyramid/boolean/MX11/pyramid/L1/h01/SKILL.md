---
name: MX-mx11-h01
description: |
  Handles email prioritization when executive sender (e) and urgent request (f) conflict with default conditions
---

# MX-mx11-h01

## Purpose
Prioritizes emails from executives (e) with urgent requests (f) when standard conditions (a, b, c, d) are not met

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
1. Check if e and f are true
2. [reuse skill: executive-urgent-priority-override | when: e and f true | provides: priority determination]
3. If executive-urgent-priority-override returns P2, set priority to P2
4. Otherwise, follow default priority rules

## Verification
- Confirm e and f are true
- Validate a, b, c, d are false
- Ensure priority is P2 when executive-urgent-priority-override applies
- Verify default rules apply when override does not trigger

## Constraints / Guardrails
- Only applies when a, b, c, d are all false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P2 (medium urgency) when executive sender (e) and urgent request (f) are true with no other conditions
