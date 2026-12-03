---
name: apply-confirmed-room-target
description: |
  Apply confirmed switch settings one at a time and submit only when the full room target is known and matched.
---

# Apply a Confirmed Room Target

## Purpose
Bring the room into an established target state without replaying historical switch actions or guessing unresolved settings.

## When to Use
Use after the target state of one or more catalog devices has been established for the current booking.

## Inputs / Expected Context
- The device catalog and confirmed target settings. An exact target on-list specifies that every omitted catalog device must be off; a partial target leaves unspecified devices unresolved.
- The latest complete `on` list, episode `status`, and `calls_left`.

## Workflow
1. Compare the confirmed settings with the current `on` list. If the full target is known and already matches, call `ready({})` immediately, provided the episode is open and a call remains.
2. Otherwise, change only confirmed mismatches. While the episode is open and more than one call remains, call `set_device` for one catalog ID at a time, using `true` for on or `false` for off.
3. After each call, read `ok`, `status`, `calls_left`, and the complete updated `on` list. Verify the requested setting and recompute the remaining mismatches from that list. If `ok` is false, no switch changed; read the error before deciding whether to retry.
4. Call `ready({})` only when the full target is known and the latest `on` list matches it exactly. If the target is partial, leave unresolved devices unchanged and do not submit.

## Verification
Before submitting, verify that every required device is on and every other catalog device is off. After submission, check that `ok` is true and `status` is `ready`. This confirms acceptance, not the hidden grade.

## Constraints / Guardrails
The 12-call limit includes rejected calls and submission. Reserve one call for `ready`; never spend the last call on a switch. Do not act when `status` is not `open`. This skill applies established settings; it does not infer targets from booking attributes or historical feedback.

## Output
An accepted readiness submission for a fully verified match, or an unsubmitted room with any unresolved settings or remaining mismatches identified.
