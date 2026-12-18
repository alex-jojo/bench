---
name: multi-select-ol02-r12
description: |
  Determines required sections based on employee attributes, delegating appointment and remote access requirements to a shared atomic skill.
---

# multi-select-ol02-r12

## Purpose
Determines required sections based on employee attributes, delegating appointment and remote access requirements to a shared atomic skill.

## When to Use
- When `cross_city_move = true` and `support_requested = true`
- When `normally_remote = true` and `support_requested = true`

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: a/f]
2. If `support_requested = true`, add "x" (Referral award) and "y" (Anniversary benefit)

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "x" and "y" are added when support_requested is true

## Constraints / Guardrails
- Relies on appointment-remote-access for mandatory sections
- Assumes support_requested triggers x and y
- Does not handle conditional requirements for other sections

## Output
Set containing "a"/"f" (based on attributes) and "x"/"y" (when support_requested = true)
