---
name: multi-select-mr01-r19
description: |
  Establish the switch settings supported by R19 for matching bookings and delegate their application.
---

# R19 Provisional Room Setup

## Purpose
Use R19 to identify confirmed switch settings without treating a failed setup as a complete target.

## When to Use
Use only when presentation, training, large meeting, and breakout groups are all true, and remote attendees is false.

## Inputs / Expected Context
The current booking attributes, the full device catalog, the latest room observation, and any additional evidence for the same booking profile.

## Workflow
1. Confirm that all five booking attributes match R19.
2. Record `a`, `c`, and `e` as **on**, and `d`, `f`, and `y` as **off**. Each of these six corrections earned `reward: 1` and remained in effect at submission. The failed final result does not invalidate those corrections.
3. Rule out the exact submitted on-list `[a,b,c,e,x]`: R19’s `ready()` call was accepted, but `task_success` was false. If the eight observed IDs are the full catalog, at least one of `b` and `x` must be off. Neither was tested individually, so either one or both could be off. If the catalog contains additional switches, an omitted required switch could instead explain the failure. Use the full catalog and any additional evidence to resolve the unknowns.
4. Pass the confirmed settings and latest room observation to the shared skill. Treat the target as partial until every catalog device’s setting is established.

[reuse skill: apply-confirmed-room-target | when: switch settings are confirmed for a matching booking | provides: apply and verify confirmed settings, reserve a call for ready, and submit only when the full target is known and matched]

## Verification
Check that the booking matches all five attributes, that the six credited settings are preserved, and that any additional settings are supported by evidence beyond the failed submission.

## Constraints / Guardrails
R19 rules out “never on” for `a`, `c`, and `e` and “always on” for `d`, `f`, and `y`. It establishes no constant rule or attribute dependency. Do not infer the individual target for `b` or `x` from the failed result alone.

## Output
Confirmed settings for the matching booking, with unresolved devices kept distinct from confirmed ones. The shared skill handles application and readiness submission.
