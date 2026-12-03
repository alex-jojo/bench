---
name: multi-select-mr01-r01
description: |
  Use R01 evidence to identify the exact room target for a small breakout meeting without a presentation, remote attendees, or training.
---

# Set Up the Room for the R01 Booking Profile

## Purpose
Recognize the booking profile covered by R01 and use its confirmed target without assuming the same settings apply to other bookings.

## When to Use
Use the R01 target when all five attributes match: no presentation, no remote attendees, no training, a small group, and planned breakout groups.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, the latest complete `on` list, the episode status, and the remaining call count.

## Workflow
1. Check all five booking attributes. For an exact match, the target on-list is `["a","b"]`: `a` and `b` must be on, and every other catalog device must be off, regardless of the starting state.
2. [reuse skill: apply-confirmed-room-target | when: confirmed settings are available for the current booking | provides: verified switch changes and readiness submission only after a complete match]

## Verification
In R01, turning `a` on and turning `d` and `x` off each earned reward 1 in steps 1–3. The successful `ready` call in step 4 confirmed that `b`, which started on and stayed on, belonged on and that every device omitted from the final on-list belonged off, including untouched devices.

## Constraints / Guardrails
R01 rules out *never on* for `a` and `b` and *always on* for every other device. It does not prove the converse: `a` could be always on or depend on breakout groups, and `d` could be never on or depend on presentations. For a different booking profile, retain all per-device rules using at most two attributes that fit the evidence until more records distinguish them.

A rewarded correction establishes that switch’s target for the recorded booking even if the episode later fails. A zero reward or failed submission alone does not identify a wrong switch.

## Output
For an exact profile match, the confirmed target `["a","b"]` and the readiness outcome from applying it. For other profiles, R01 provides evidence that narrows the candidate rules, not a complete target.
