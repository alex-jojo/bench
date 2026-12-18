---
name: state-prediction-r10-h13
description: |
  Skill: Button Effects and Relationship Classification with Track Presence Check
---

## Purpose
Classifies the relationship between inspection pair stations and applies toggle rules based on track presence in the initial map state.

## When to Use
When evaluating button press effects for inspection pairs (AB, CD, BE) in the initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (e.g., AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: evaluating initial track presence | provides: direct/disconnected classification]
   - Confirm AB, CD, or BE tracks are absent in the initial state
   - Classify relationship as **disconnected** (no direct track) or **direct** (track present)
2. Apply button-specific toggle rules:
   - **K1 (AB):** Add AB if disconnected, remove AB if direct
   - **K2 (CD):** Add CD if disconnected, remove CD if direct
   - **K3 (BE):** Add BE if disconnected, remove BE if direct
3. Document observed behavior from trajectory data (e.g., K2 removing CD when present)

## Verification
- Confirm track-presence-check returns "disconnected" for AB, CD, BE in initial state
- Validate toggle rules align with trajectory observations (e.g., K2 removes CD when present)

## Constraints / Guardrails
- Only applies to initial map state relationships
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections or dynamic state changes beyond single button press

## Output
- Pre-press relationship classification (disconnected for all inspection pairs)
- Toggle action for each button (add/remove corresponding track)
