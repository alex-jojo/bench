---
name: multi-select-mr10-r12
description: |
  Provisional Skill for Instance R12 with breakout-group delegation
---

# Provisional Skill for Instance R12

## Purpose
Provisionally activate devices **a, b, c, d, e** when **presentation** and **training** are both true, delegating **a** and **b** to a shared breakout-group rule when applicable.

## When to Use
- When **presentation = true** and **training = true**, regardless of other attributes (e.g., `remote_attendees`, `large_meeting`, or `breakout_groups`), as these were all false in the original example.

## Inputs / Expected Context
- Observation of **presentation = true** and **training = true** in the current booking.
- Potential presence of `breakout_groups: true` (if applicable).

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: a and b on]
2. If `breakout_groups: false` (default), turn on device **a** if not already on.
3. If `breakout_groups: false` (default), turn on device **b** if not already on.
4. Turn on device **c** if not already on.
5. Turn on device **d** if not already on.
6. Turn on device **e** if not already on.

## Verification
- Confirm **a** and **b** are on (via breakout-group rule if `breakout_groups: true`, or manually if false).
- Confirm **c, d, e** are on in the final `on-list`.

## Constraints / Guardrails
- Delegates **a** and **b** activation to `breakout-groups-activate-a-b` when `breakout_groups: true` (even if not explicitly required by this rule's original conditions).
- Otherwise, manually activates **a** and **b** as part of the **presentation + training** setup.
- Does not address devices **f** or **y** (which may be context-dependent).

## Output
- Devices **a, b, c, d, e** are on, satisfying both breakout-group requirements (if applicable) and the **presentation + training** setup.
