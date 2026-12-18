---
name: multi-select-ol03-r18
description: |
  Represents the scenario where relocation support is requested but no cross-city move occurs
---

# Relocation Support Request Handling

## Purpose
Determines section requirements when relocation support is requested but no cross-city move is involved

## When to Use
When `support_requested = true` and `cross_city_move = false`

## Inputs / Expected Context
- `support_requested` boolean
- `cross_city_move` boolean

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
[reuse skill: multi-select-ol03-r02 | when: support_requested = true and cross_city_move = false | provides: referral award section]
[reuse skill: multi-select-ol03-r03 | when: support_requested = true and cross_city_move = false | provides: anniversary benefit section]

## Verification
Confirm presence of sections 'a', 'x', and 'y' in the onboarding draft

## Constraints / Guardrails
- Must include 'a' section regardless of other conditions
- 'e' section remains optional
- Cannot omit 'x' and 'y' when conditions are met

## Output
Onboarding draft containing mandatory appointment, referral award, and anniversary benefit sections
