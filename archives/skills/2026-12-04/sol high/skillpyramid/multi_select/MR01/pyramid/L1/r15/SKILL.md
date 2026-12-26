---
name: multi-select-mr01-r15
description: |
  Infer confirmed switch settings for the R15 booking and apply them without treating partial evidence as a complete room target.
---

# Room Setup for the R15 Booking

## Purpose
Use the R15 historical record to establish which switches must be on or off for a matching booking and identify which settings still need evidence.

## When to Use
Use when all five R15 attributes match: no presentation, remote attendees, a training session, a large group, and breakout groups.

## Inputs / Expected Context
The current booking attributes, the device catalog, the R15 historical record, any additional policy evidence, and the latest room observation.

## Workflow
1. Confirm that all five booking attributes match R15.
2. Record the settings established by R15:
   - **On: `a`, `b`, `e`, `f`.** Turning on `a`, `b`, and `e` from off earned 1 each in steps 1–3. In step 4, `f` started on and its first valid change to off earned 0. If off had been its target, that change would have earned 1, so `f` must be on.
   - **Off: `x`.** Turning `x` off from on earned 1 in step 5.
   - **Unresolved: `d` and any other untested catalog switches.** `d` stayed on throughout, so this record does not establish its target.
3. Evaluate each switch separately. Retain constant rules and rules using at most two booking attributes only if they agree with the evidence. R15 rules out never-on for `a`, `b`, `e`, and `f`, and always-on for `x`. It does not distinguish the opposite constants from conditional rules that give the same settings for R15.
4. [reuse skill: apply-confirmed-room-target | when: at least one current switch target is confirmed | provides: apply and verify confirmed settings, reserve one call for ready, and submit only when the complete target matches]

## Verification
Check that each inferred setting follows from the switch’s starting state and recorded action. R15 ended with `[a,b,d,e]`; `ready()` returned `ok: true`, but `task_success` was false. The missing `f` explains the failure, but the record does not show whether restoring `f` alone would have made the room correct.

## Constraints / Guardrails
Do not treat a failed final on-list as the target, a zero reward alone as proof of a setting, or an untested switch as confirmed. R15 alone does not establish the full target.

## Output
Confirmed settings for the matching booking and an explicit list of unresolved switches. The room remains unsubmitted unless the complete target is established and verified.
