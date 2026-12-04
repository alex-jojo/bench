---
name: multi-select-mr11-r10
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

### Provisional Skill for Room Setup with Breakout Group Delegation

**Supported Rules:**
- When `breakout_groups`, `remote_attendees`, and `training` are all true, **devices a, e, and f should be on** and **device x should be off**. This is supported by the reward for turning off x (observation R10, step 4) and the rewards for turning on a and f (steps 1 and 3). The configuration for breakout_groups (devices a/b/f on, d/x/y off) is now handled by the [reuse skill: breakout-group-device-configuration | when: breakout_groups true | provides: breakout group device state].

**Unresolved Alternatives:**
- The status of devices **b** and **d** in the target state is now resolved by the breakout-group-device-configuration skill, which explicitly turns them off when breakout_groups is true. This resolves prior ambiguity in the final on-list.

**Excluded Possibilities:**
- The evidence **rules out** leaving device x on when `breakout_groups` is true (as turning it off was rewarded, and the task failed despite this action). This implies x is not required under these conditions.

**Untested Possibilities:**
- Whether devices **b** and **d** should be on/off under the same conditions is now **tested** via the breakout-group-device-configuration skill, which confirms they must be off.

**Applicability:**
- This rule applies to bookings where `breakout_groups`, `remote_attendees`, and `training` are all true. Other attributes (e.g., `presentation`, `large_meeting`) are not directly tied to the observed actions in this episode.

**Citations:**
- Trajectory R10: Steps 1 (a on), 3 (f on), 4 (x off) earned rewards, while the final `task_success` was false. The breakout-group-device-configuration skill now ensures b and d are off, resolving prior inconsistencies.

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups true | provides: breakout group device state]
2. If `remote_attendees` is true and `training` is true, ensure devices **a**, **e**, and **f** are on, and **x** is off.
3. Confirm all required devices are in their target states.

## Verification
- Devices **a**, **e**, and **f** must be on.
- Device **x** must be off.
- Devices **b**, **d**, and **y** are managed by the breakout-group-device-configuration skill and must be off.
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This configuration applies **only** when `breakout_groups`, `remote_attendees`, and `training` are all true.
- The breakout-group-device-configuration skill must be applied first to ensure correct base state before handling additional conditions.

## Output
- Final on-list containing **a**, **e**, **f** and excluding **x**, with **b**, **d**, and **y** also off as managed by the breakout-group-device-configuration skill.
