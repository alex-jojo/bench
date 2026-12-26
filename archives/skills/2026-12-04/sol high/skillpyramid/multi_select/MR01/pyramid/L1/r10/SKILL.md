---
name: multi-select-mr01-r10
description: |
  Use R10’s historical rewards to identify confirmed switch targets without treating its failed final state as the room target.
---

# Infer Room Targets from R10

## Purpose
Separate the switch settings confirmed by R10 from those that still need evidence.

## When to Use
Use R10’s confirmed settings when the current booking matches all five attributes: no presentation, everyone attending in person, training, a small group, and breakout groups. For other bookings, use R10 only as evidence about the venue’s fixed policy.

## Inputs / Expected Context
The current booking attributes, device catalog, room observation, R10 record, and any additional policy evidence.

## Workflow
1. For an exact R10 match, record `a` as on and `d` and `x` as off, regardless of their current settings. R10 started with `[b,d,x]`; turning `a` on and turning `d` and `x` off each earned reward `1`, confirming those targets.
2. Do not copy R10’s final on-list `[a,b]`. The `ready` call was accepted, but `task_success` was false. The three credited settings remained correct, so `b` needed to be off, another catalog device needed to be on, or both. R10 never changed `b`, and the zero reward on `ready` does not resolve its target. If the catalog contains only `a`, `b`, `d`, and `x`, then `b` must be off and the exact target on-list is `[a]`.
3. Use any additional evidence to resolve the remaining settings, evaluating each device separately. For a different booking, infer the settings from the policy evidence rather than carrying over R10’s targets.

[reuse skill: apply-confirmed-room-target | when: one or more switch targets are confirmed for the current booking | provides: apply and verify only confirmed mismatches, reserve a call for ready, and submit only when the full target is known and matched]

## Verification
Check all five booking attributes before applying R10’s confirmed settings. Before treating `[a]` as the exact target from R10 alone, verify that the catalog contains no devices beyond `a`, `b`, `d`, and `x`.

## Constraints / Guardrails
R10 rules out “never on” for `a` and “always on” for `d` and `x`. It does not show whether `a` is always on or depends on booking attributes, or whether `d` and `x` are never on or depend on booking attributes. Each device’s rule may depend on at most two attributes. Do not guess unresolved settings.

## Output
Confirmed settings for the current booking, with any unresolved devices left unchanged and the room unsubmitted until the full target is known and matched.
