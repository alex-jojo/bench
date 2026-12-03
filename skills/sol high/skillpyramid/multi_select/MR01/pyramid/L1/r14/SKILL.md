---
name: multi-select-mr01-r14
description: |
  Use R14 to establish confirmed switch settings for a large, in-person training session with a presentation and no breakouts.
---

# Interpret R14 Room Setup Evidence

## Purpose
Distinguish the switch settings R14 confirms from those its failed submission leaves unresolved.

## When to Use
Use when the booking is a large, in-person training session with a presentation and no breakout groups.

## Inputs / Expected Context
Use the current booking attributes, the full device catalog, and the R14 record. R14 earned `reward: 1` on four switch changes and submitted `[a, c, e]` with `task_success: false`.

## Workflow
1. For a matching booking, treat `c` and `e` as confirmed on and `d` and `y` as confirmed off. Each change earned `reward: 1`, and all four settings remained correct at submission.
2. Reject `[a, c, e]` as the complete target. Since the four credited settings were correct, at least one untouched setting was wrong: `a` needed to be off, an unlisted catalog device needed to be on, or both. If `a`, `c`, `d`, `e`, and `y` are the entire catalog, the exact target is `[c, e]`. Otherwise, R14 alone does not settle `a` or identify which additional devices should be on.
3. [reuse skill: apply-confirmed-room-target | when: one or more current-booking settings are confirmed | provides: one-at-a-time mismatch correction, updated on-list verification, and reserved readiness submission only on a complete match]

## Verification
Check the catalog before treating `[c, e]` as exact. A partial target is not enough to submit, even if every confirmed setting matches.

## Constraints / Guardrails
Do not generalize from one booking. R14 rules out *never required* for `c` and `e` and *always required* for `d` and `y`, but it does not distinguish the opposite constant rules from attribute-based rules that agree on this booking. Evaluate each switch separately using additional evidence. The zero reward on `ready` does not identify the error.

## Output
Apply the confirmed settings and submit only when the full target is known and matched. Otherwise, leave unresolved settings unchanged and the room unsubmitted.
