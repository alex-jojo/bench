---
name: button-press-effect-r10-h20
description: |
  Determines button press effects based on pre-press relationship classification using track presence checks
---

## Purpose
Evaluates button press effects by classifying pre-press relationships using track presence checks and applying toggle rules for inspection pairs.

## When to Use
When determining the effect of pressing K1 (AB), K2 (CD), or K3 (BE) based on the initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: initial state evaluation | provides: direct/disconnected classification]
   - Classifies AB, CD, or BE as "disconnected" (absent in initial tracks)
2. Apply toggle rules based on inspection pair:
   - **K1 (AB):** Toggles AB track (add if disconnected, remove if direct)
   - **K2 (CD):** Toggles CD track (add if disconnected, remove if direct)
   - **K3 (BE):** Toggles BE track (add if disconnected, remove if direct)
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
