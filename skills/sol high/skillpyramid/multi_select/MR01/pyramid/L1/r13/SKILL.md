---
name: multi-select-mr01-r13
description: |
  Establish the exact room target for the booking profile confirmed by the successful R13 episode and delegate switch changes and submission.
---

# Room Setup for the R13 Booking Profile

## Purpose
Use R13 to establish the complete target state for a booking with the same five attributes.

## When to Use
Use only when a presentation is planned, no one will attend remotely, the booking is a training session, the group is small, and attendees will split into breakout groups.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest room observation, including the complete on-list, episode status, and remaining calls.

## Workflow
1. Verify that all five booking attributes match R13.
2. Use `a`, `b`, `c`, and `e` as the exact target on-list. Every other catalog device must be off, including `d` and `y`.
3. [reuse skill: apply-confirmed-room-target | when: the current booking matches R13 and the exact target is established | provides: verified switch changes and readiness submission]

## Verification
R13 started with `a`, `d`, and `y` on. Turning `b`, `c`, and `e` on and turning `d` and `y` off each earned reward 1. Device `a` stayed on. The final `ready()` call showed `[a, b, c, e]` with `task_success: true`, confirming the complete target despite the submission’s reward of 0.

## Constraints / Guardrails
R13 rules out any per-device rule that predicts a different setting for this profile. It does not distinguish a constant rule from a matching one- or two-attribute rule. For example, `b` could be always on or depend on presentation or training; `d` could be never on or required for a large group. R13 alone does not establish a target for any other booking profile.

## Output
The confirmed exact on-list `[a, b, c, e]` for a matching booking, with readiness submitted only after the delegated skill verifies the full match.
