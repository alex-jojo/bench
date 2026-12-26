---
name: multi-select-mr01-r20
description: |
  Verify the exact room target for bookings that match R20 and delegate application of confirmed switch settings.
---

# Verify the R20 Room Target

## Purpose
Use the successful R20 episode to establish the target for a booking with the same five attributes, even if its switches start in a different state.

## When to Use
Use when checking whether the current booking matches R20 or determining what R20 establishes about an individual device.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest `on` list, `status`, and `calls_left`.

## Workflow
1. Check all five attributes. R20 matches when `presentation`, `remote_attendees`, `training`, and `breakout_groups` are true and `large_meeting` is false.
2. For a match, the exact target on-list is `a, b, c, d, e, f`. Every other catalog device must be off. For a nonmatch, evaluate each device separately and confirm a setting only if all rules consistent with the available evidence agree for the current booking.
3. [reuse skill: apply-confirmed-room-target | when: current booking settings are confirmed | provides: verified switch changes and submission only when the full target matches]

## Verification
In R20, turning on `a`, `c`, and `e` and turning off `x` and `y` each earned `reward: 1`, confirming those corrections. `b`, `d`, and `f` started on and were untouched. The successful submission with final on-list `a, b, c, d, e, f` confirms the complete target, including those unchanged devices.

## Constraints / Guardrails
R20 rules out “never on” and “on only for large meetings” for `a`–`f`, and “always on” and “on whenever there is a presentation” for `x` and `y`. It does not distinguish “always on” from “on when presenting” for `a`–`f`, or “never on” from “on for large meetings” for `x` and `y`. Retain all consistent rules and leave settings unresolved where they disagree. A zero reward alone does not establish a target, and a failed submission does not identify which switch was wrong.

## Output
The exact target for an R20 match, or only the individually confirmed settings for a nonmatching booking, passed to the shared application skill.
