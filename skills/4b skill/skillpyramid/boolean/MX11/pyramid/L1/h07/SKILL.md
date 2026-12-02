---
name: MX-mx11-h07
description: |
  Determines priority based on email content, with override for executive urgency when standard conditions are not met
---

# MX-mx11-h07: Email Priority Determination

## Purpose
Assess email priority based on content factors, with an override for executive urgency when no other conditions apply.

## When to Use
- "No workaround available" (c: true)
- Executive sender (e: true) with urgent request (f: true) and no other conditions (a, b, c, d: false)
- Standard priority rules when no overriding conditions apply

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f true, a, b, c, d false | provides: P2]
2. If step 1 not triggered, check if c is true:
   - If c is true, set priority to P0
   - Else, follow default priority rules (P3 unless overridden)

## Verification
- Confirm e and f are true with a, b, c, d false → P2 via reuse
- Validate c is true → P0
- Ensure default rules apply when no overriding conditions are met

## Constraints / Guardrails
- Only applies when a, b, c, d are false and e/f are true
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P0 (critical) if c is true, P2 (medium) if executive urgency override applies, else P3 (standard)
