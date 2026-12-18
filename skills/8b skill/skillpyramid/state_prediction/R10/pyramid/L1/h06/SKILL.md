---
name: button-press-toggle-rule
description: |
  Determines track toggle action based on pre-press relationship using track presence check
---

## Purpose
Determines whether to add or remove a track based on the pre-press relationship classification from track-presence-check.

## When to Use
When evaluating the effect of a button press on a track between inspection pair stations.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)
- Initial map state tracks: ["AD", "AE", "BC", "DE"]

## Workflow
1. [reuse skill: track-presence-check | when: initial state | provides: direct/disconnected classification]
2. If the inspection pair's track is **direct** (present in initial state):
   - Pressing the button **removes** the track (flips to disconnected)
3. If the inspection pair's track is **disconnected** (absent in initial state):
   - Pressing the button **adds** the track (flips to direct)

## Verification
- Confirm track-presence-check returns "disconnected" for AB, CD, BE in initial state
- Validate toggle logic matches trajectory observations (e.g., K3 adds BE when disconnected)

## Constraints / Guardrails
- Only applies to initial map state relationships
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections

## Output
- "add" if inspection pair track is disconnected
- "remove" if inspection pair track is direct
