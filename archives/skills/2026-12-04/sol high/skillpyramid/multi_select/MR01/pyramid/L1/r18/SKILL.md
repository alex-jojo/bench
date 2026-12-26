---
name: multi-select-mr01-r18
description: |
  Use R18 to confirm three switch settings for a matching booking without mistaking its failed submission for the full target.
---

# Set Up the Room Using R18

## Purpose
Determine which switch settings R18 confirms and what remains unresolved before submitting the room as ready.

## When to Use
Use R18 when the booking has a presentation, remote attendees, a large group, and breakout groups, but no training.

## Inputs / Expected Context
The current booking attributes, the device catalog, the current on-list, and the R18 historical record.

## Workflow
1. Match all five booking attributes. For a matching booking, confirm that `a`, `b`, and `f` must be on regardless of their starting states. In R18 steps 1–3, each started off and earned `reward: 1` when turned on. The failed submission does not undo those confirmations.
2. Treat R18’s final on-list `[a,b,c,e,f]` as a known incorrect target. Since `a`, `b`, and `f` were correct, at least one of `c` or `e` needed to be off, at least one omitted catalog device needed to be on, or both. Neither `c` nor `e` was tested individually; both could correctly be on only if another required device was missing.
3. Use additional evidence to resolve the remaining settings before submitting.  
   [reuse skill: apply-confirmed-room-target | when: the full target for the current booking is established | provides: verified switch changes with one call reserved for readiness submission, or immediate submission if already matched]

## Verification
Confirm that the inferred target for the R18 profile includes `a`, `b`, and `f` and differs from `[a,b,c,e,f]`. The historical `ready` call’s `ok: true` and zero reward do not identify any mismatch.

## Constraints / Guardrails
Evaluate each device independently under the two-attribute limit. For `a`, `b`, and `f`, R18 rules out “never required,” but “always required” and conditions such as “when there is a presentation” or “when there is no training” still fit. R18 alone does not establish settings for other booking profiles. Do not submit from partial evidence.

## Output
For a matching booking, confirmed on-settings for `a`, `b`, and `f`, with any remaining uncertainty left explicit. Submit readiness through the referenced skill only after the full target is established.
