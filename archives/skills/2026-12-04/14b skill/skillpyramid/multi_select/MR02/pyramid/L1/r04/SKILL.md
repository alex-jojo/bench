---
name: multi-select-mr02-r04
description: |
  Provisional Skill with Local Reuse for Training Breakout Groups
---

### Provisional Skill with Local Reuse

**Rule:** When `training`, `breakout_groups`, and `large_meeting` are all true, devices **a**, **b**, and **e** must be on while all others are off.

**Evidence:**  
- Trajectory **R04** confirmed that `training: true`, `breakout_groups: true`, and `large_meeting: true` required **a** and **b** (initially off) to be turned on, with **e** (initially on) remaining on. Devices **f** and **y** were turned off, validating their exclusion under these conditions.  
- The `ready()` call succeeded after this configuration, confirming the target state `[\"a\", \"b\", \"e\"]`.

**Applicability:**  
- This rule applies only when `training`, `breakout_groups`, and `large_meeting` are all true. It does not address `presentation` or `remote_attendees` (both false in R04), which may have different requirements in other contexts.

**Unresolved Alternatives:**  
- A single example cannot confirm if **a**, **b**, or **e** are *always* required for these attributes. Other combinations (e.g., `training: true` alone) might require different configurations.  
- The exclusion of **f** and **y** assumes they are unnecessary here, but other episodes might require them under different conditions.

**Caveat:** This provisional rule is derived from one successful episode and should be tested against additional cases to validate consistency.

## Workflow
1. Verify that `training`, `breakout_groups`, and `large_meeting` are all true in the booking attributes.
2. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensures **a** and **b** are on, others off]
3. Check if device **e** is on. If not, turn it on.
4. Confirm that **a**, **b**, and **e** are on using the `ready()` call.

## Verification
- Final on-list must be exactly `["a", "b", "e"]`.
- No other devices should be on.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when `training`, `breakout_groups`, and `large_meeting` are all true**.
- Conflicts with other attributes (e.g., `presentation`, `remote_attendees`) are resolved by higher-level skills extending this rule.
- This skill builds on the `breakout-group-device-control` skill to handle additional requirements for **e** when training and large meetings are active.

## Output
- Devices **a**, **b**, and **e** are on.
- All other devices are off.
- The room is marked as ready (`ready()` call succeeds).
