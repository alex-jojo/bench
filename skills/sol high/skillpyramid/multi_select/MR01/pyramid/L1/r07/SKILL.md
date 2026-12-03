---
name: multi-select-mr01-r07
description: |
  Use R07 to identify confirmed switch settings for a large meeting with breakout groups and distinguish them from unresolved settings.
---

# Room Setup — R07 Evidence

## Purpose
Determine which switch settings R07 confirms for its booking profile without treating a failed submission as a complete target.

## When to Use
Use when the current booking is a large meeting with breakout groups and has no presentation, remote attendees, or training.

## Inputs / Expected Context
Use the current booking attributes, the device catalog, and R07’s starting state, switch results, and failed final submission. Use any additional evidence for the same booking profile to resolve unknown settings.

## Workflow
1. Confirm that all five booking attributes match R07.
2. Record `a` and `b` as **on** and `d` and `f` as **off**. Each of these changes earned `reward: 1` in R07, confirming its target state despite the failed submission.
3. Record `y` as **off**. It started off, and its first successful change to on earned `reward: 0`. That change would have earned 1 if on were the target, so `y` was wrong in the submitted on-list `[a,b,e,y]`.
4. Leave `e` and all other unconfirmed catalog devices unresolved unless additional evidence establishes their targets. `e` started on and was never tested. `[a,b,e]` could be the exact target, but the failed submission cannot establish that because `y` was already wrong.

[reuse skill: apply-confirmed-room-target | when: switch settings are confirmed for the current booking | provides: applies and verifies confirmed settings and submits only when the full target is known and matched]

## Verification
Check that the booking matches R07 on all five attributes and that each confirmed setting follows from the recorded switch result. Do not count an unresolved setting as verified just because it appeared in the submitted on-list.

## Constraints / Guardrails
A zero on a repeat or no-op does not support the same inference as the first successful change to `y`. The failed submission alone does not identify any additional mistake. R07 rules out “never on” for `a` and `b` and “always on” for `d`, `f`, and `y`; the opposite constants and compatible rules using one or two booking attributes remain possible.

## Output
For the matching profile, `a` and `b` are confirmed on, `d`, `f`, and `y` are confirmed off, and all other catalog settings remain unresolved unless additional evidence establishes them.
