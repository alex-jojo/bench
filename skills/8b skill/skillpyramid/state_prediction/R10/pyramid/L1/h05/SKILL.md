---
name: state-prediction-r10-h05
description: |
  Skill: Button K1 Toggles AB Based on Track Presence Check
---

## Purpose
Determines the pre-press relationship for AB using track presence checks and applies K1's toggle effect.

## When to Use
When evaluating the initial state relationship for inspection pair AB before a K1 button press.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair: AB

## Workflow
1. [reuse skill: track-presence-check | when: inspecting AB | provides: direct/disconnected classification]
   - Confirm AB track absence in initial state (["AD", "AE", "BC", "DE"]).
2. Classify pre-press relationship:
   - If track exists → **Direct**
   - If track does not exist → **Disconnected**
3. Apply K1 action to toggle AB track:
   - If **Disconnected**, add AB (establish direct relationship)
   - If **Direct**, remove AB (establish disconnected relationship)

## Verification
- Confirm initial state tracks lack AB.
- Validate track-presence-check returns "disconnected" for AB.
- Ensure K1 toggles AB as expected.

## Constraints / Guardrails
- Only valid for initial map state.
- Relies on track-presence-check for direct/disconnected classification.
- Does not account for indirect connections or dynamic changes during button presses.

## Output
- Pre-press relationship: **Disconnected** (AB absent in initial state).
- Post-press: AB track added, direct relationship established.
