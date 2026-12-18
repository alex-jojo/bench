---
name: track-toggle-via-inspection-pairs
description: |
  Toggles tracks based on inspection pairs using pre-press relationship classification
---

# Track Toggle via Inspection Pairs

## Purpose
Toggles tracks between inspection pair stations based on pre-press relationship classification.

## When to Use
When evaluating button press effects for inspection pairs (AB, CD, BE) with known initial track states.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: initial state | provides: direct/disconnected classification]
   - Classifies AB, CD, or BE as "disconnected" (initial state lacks these tracks)
2. Apply toggle rules based on classification:
   - If "disconnected" → add the inspection pair track
   - If "direct" → remove the inspection pair track
3. Update map state and evaluate post-press relationships

## Verification
- Confirm initial tracks ["AD", "AE", "BC", "DE"] lack AB, CD, BE
- Validate toggle logic matches trajectory observations (e.g., K2 removes CD when present)

## Constraints / Guardrails
- Only applies to initial map state relationships
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections or dynamic state changes beyond single button press

## Output
- Toggle action for each button (add/remove corresponding track)
- Updated map state after button press
