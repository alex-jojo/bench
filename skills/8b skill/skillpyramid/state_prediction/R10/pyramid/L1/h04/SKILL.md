---
name: track-toggle-r10-h04
description: |
  Toggles tracks based on pre-press relationship determined by track presence check
---

## Purpose
Toggles tracks between stations based on their pre-press relationship (direct/disconnected) using track presence checks.

## When to Use
When evaluating button press effects for inspection pairs (AB, CD, BE) in the initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (e.g., AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: initial state | provides: direct/disconnected classification]
   - For AB: returns "disconnected" (track absent)
   - For CD: returns "disconnected" (track absent)
   - For BE: returns "disconnected" (track absent)
2. Apply toggle rules based on inspection pair:
   - **K1 (AB)**: Toggles AB (add if absent, remove if present)
   - **K2 (CD)**: Toggles CD (add if absent, remove if present)
   - **K3 (BE)**: Toggles BE (add if absent, remove if present)
3. Document observed behavior from trajectory data (e.g., K2 removes CD in first step)

## Verification
- Confirm track-presence-check returns "disconnected" for all inspection pairs
- Validate toggle rules align with trajectory observations (e.g., K2 removes CD when present)

## Constraints / Guardrails
- Only applies to initial map state relationships
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections or dynamic state changes beyond single button press

## Output
- Pre-press relationship classification (disconnected for all inspection pairs)
- Toggle action for each button (add/remove corresponding track)
