---
name: MX-mx11-h02
description: |
  Assigns priority to emails from executives (e) when no other urgent conditions (a, b, c, d) are met, leveraging a shared urgency override mechanism.
---

# MX-mx11-h02

## Purpose
Assigns priority to emails from executives (e) when no other urgent conditions (a, b, c, d) are met, leveraging a shared urgency override mechanism.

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
1. [reuse skill: executive-urgent-priority-override | when: e: true and f: true and a: false and b: false and c: false and d: false | provides: urgency override logic]
2. If executive-urgent-priority-override applies, set priority to P2
3. Else, follow default priority rules (e: true → P1)

## Verification
- Confirm e: true, f: true, a/b/c/d: false
- Validate priority is P2 when conditions are met
- Ensure default P1 is applied when override does not apply

## Constraints / Guardrails
- Only triggers when a, b, c, d are all false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P2 (medium urgency) when executive sender (e) and urgent request (f) are true with no other conditions, or P1 as default when override does not trigger
