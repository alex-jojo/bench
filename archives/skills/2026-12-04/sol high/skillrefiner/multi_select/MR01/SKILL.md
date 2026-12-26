---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the current booking, the full device catalog, and the instance's recorded evidence. Identify all five booking attributes: presentation, remote_attendees, training, large_meeting, and breakout_groups.

## Procedure

1. **Look for an exact successful match.** If a recorded attempt has `task_success=true` and matches all five booking attributes, use its complete final on-list as the exact target, regardless of either attempt's starting state. Every listed device belongs on, even if it was never toggled; every unlisted catalog device belongs off. Do not copy the final on-list from a failed attempt or from a booking with different attributes.
2. **If there is no exact successful match, infer each device's target from the records.** A successful attempt gives every device's target for that booking. In any historical attempt, find each switch's first successful change away from its starting setting: reward `1` confirms the new setting as the target; reward `0` confirms the starting setting as the target. A zero on a no-op, rejected call, later toggle, or `ready` does not establish a target. An untouched switch's starting setting is not target evidence, and a failed final setup only rules out that complete configuration; it does not identify which device was wrong.
3. **Resolve the full catalog before submitting.** For each device, consider the fixed venue rules consistent with the evidence: always on, always off, or a rule depending on at most two booking attributes. Use records from other bookings to narrow those rules. A device's current target is resolved if all remaining rules agree for this booking, even if they differ for other bookings. If a target is unresolved, revisit the evidence rather than assuming the live setting is correct.
4. **Apply and verify the target.** Reserve one call for `ready`. Change only mismatched switches, one at a time, and read the updated on-list after each call. Before submitting, compare the complete live on-list with the target: no required device may be missing and no extra device may be on. Call `ready` as soon as the lists match, including immediately if they already match at the start. Confirm submission if accepted, but do not treat `ok` or `status=ready` as proof that the hidden grade passed.
