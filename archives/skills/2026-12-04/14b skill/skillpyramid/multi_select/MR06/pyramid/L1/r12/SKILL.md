---
name: multi-select-mr06-r12
description: |
  Provisional Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Configure room devices for presentation/training scenarios, delegating breakout group device configuration to a shared skill when applicable.

## When to Use
When `presentation: true` and `training: true` with `remote_attendees: false`, `large_meeting: false`, and `breakout_groups: false` (original scope), or when `breakout_groups: true` (via reuse delegation).

## Inputs / Expected Context
- Booking attributes including `presentation`, `training`, `breakout_groups`
- Initial device state (on-list)
- Policy rules for device configuration based on attribute combinations

## Workflow
1. Check if `breakout_groups` is true  
   [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device configuration]
2. If breakout_groups is false, apply presentation/training-specific rules:  
   - Turn on devices **b** and **e**  
   - Turn off devices **f** and **y**  
   - Confirm final on-list matches `["a", "b", "c", "e"]` (as validated in R12)

## Verification
Confirm that:
- Breakout group configuration is applied when `breakout_groups: true` (via reuse)
- Presentation/training-specific devices (b, e) are on and f/y are off when `breakout_groups: false`
- No conflicting device states exist across configurations

## Constraints / Guardrails
- This skill is a subset of full room setup policies
- Device configurations depend on combinations of up to two attributes
- Breakout group delegation requires `breakout_groups: true` to activate
- Cannot be used independently of other setup rules

## Output
A device configuration state that satisfies either:
- Presentation/training requirements (when breakout_groups: false)
- Breakout group requirements (when breakout_groups: true) via delegation
