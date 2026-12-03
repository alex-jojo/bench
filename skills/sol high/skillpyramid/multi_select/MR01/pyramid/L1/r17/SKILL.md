---
name: multi-select-mr01-r17
description: |
  Confirm that all five room devices are required for the R17 booking profile and use historical evidence cautiously for other profiles.
---

# Set Up the Room for the R17 Booking Profile

## Purpose
Identify the exact room target for the recorded R17 booking, regardless of which switches start on.

## When to Use
Use when a presentation is planned, at least one attendee will join remotely, there is no training, the organizer describes the group as large, and everyone will stay together.

## Inputs / Expected Context
Use the current booking attributes, device catalog, and latest room observation. For bookings that differ from R17, use any additional historical evidence to evaluate each device separately.

## Workflow
1. If all five booking attributes match R17, the exact target on-list is `a`, `b`, `c`, `d`, and `e`.
2. If any attribute differs, do not carry over the R17 target. Use additional evidence to narrow each device’s possible rules independently. A successful episode’s final on-list establishes the exact target for that booking. A reward of `1` confirms the state set by that individual correction, even if the episode ultimately failed. A zero reward or failed submission alone does not establish a device’s target.
3. Apply only the settings established for the current booking.

   [reuse skill: apply-confirmed-room-target | when: one or more device targets are confirmed for the current booking | provides: verified switch changes and readiness submission only when the full target is known and matched]

## Verification
In R17, `c` and `e` started on. Turning on `a`, `b`, and `d` earned reward `1` for each correction. The episode succeeded with all five on, confirming that the untouched `c` and `e` were required too. Check all five booking attributes before using this exact target.

## Constraints / Guardrails
For each device, R17 rules out “never required” and any rule that would turn it off for this booking. It does not distinguish “always required” from compatible rules such as “on for presentations,” “on when there is no training,” or “on when the group is large and has remote attendees.” These rules can disagree on other bookings, and different devices need not follow the same rule.

## Output
For an exact R17 match, the confirmed target is all five devices on. For any other profile, apply only settings supported by the available evidence and leave the room unsubmitted if any target remains unresolved.
