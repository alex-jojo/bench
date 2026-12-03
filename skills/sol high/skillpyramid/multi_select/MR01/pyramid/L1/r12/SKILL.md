---
name: multi-select-mr01-r12
description: |
  Use R12 evidence to establish the exact room target for a matching booking and delegate switch changes and readiness submission.
---

# Room Setup from R12 Evidence

## Purpose
Identify the complete room target supported by R12 without assuming that its device settings generalize to other bookings.

## When to Use
Use the exact R12 target when the booking includes a presentation and training, has no remote attendees, is described as small, and has no breakout groups. The target is the same regardless of which devices start on.

## Inputs / Expected Context
Use the current booking’s five attributes, the device catalog, the latest complete `on` list, the episode status, and the remaining call count.

## Workflow
1. Compare all five booking attributes with R12. For an exact match, the target on-list is `["a","b","c","e"]`; every other catalog device must be off.
2. For a different booking, evaluate each device separately. Retain every rule consistent with the evidence that is constant or uses at most two booking attributes. Confirm a device’s target only if all remaining rules agree for the current booking; otherwise leave it unresolved.
3. Pass only the confirmed settings to the application skill, distinguishing an exact on-list from partial settings.

[reuse skill: apply-confirmed-room-target | when: one or more current-booking settings are confirmed | provides: verified switch changes and readiness submission only for a complete match]

## Verification
In R12, steps 1–2 earned 1 each for turning `b` and `e` on, and steps 3–4 earned 1 each for turning `f` and `y` off. The successful submission confirmed the exact final on-list, including `a` and `c`, which were already on. Use the successful final on-list as the complete target, not just the credited changes.

## Constraints / Guardrails
R12 rules out “never on” for included devices and “always on” for excluded devices. For included devices, “always on,” “on for presentations,” “on for training,” and “on only when both are true” are all still possible on R12 evidence alone. For `f` and `y`, “never on,” “on for remote attendees,” and “on for large meetings” are still possible. These are examples, not established rules. A historical reward of 1 confirms the credited setting; a zero alone does not identify the target, and a failed submission alone does not identify which switch was wrong.

## Output
For a matching booking, the exact R12 target. For a different booking, only the settings supported by unanimous evidence-consistent rules, with any other settings left unresolved.
