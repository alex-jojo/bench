---
name: state-prediction-r10-h08
description: |
  Skill: Button Effects Based on Inspection Pair Relationship with Track Presence Check
---

## Purpose
Determines button press effects by evaluating the pre-press relationship between inspection pair stations using track presence checks.

## When to Use
When assessing how button presses (K1, K2, K3) modify track relationships based on initial map state.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: initial map state evaluation | provides: direct/disconnected classification]
2. Apply toggle rules based on inspection pair:
   - **K1 (AB):** 
     - If "direct" → remove AB
     - If "disconnected" → add AB
   - **K2 (CD):** 
     - If "direct" → remove CD
     - If "disconnected" → add CD
   - **K3 (BE):** 
     - If "direct" → remove BE
     - If "disconnected" → add BE
3. Document observed behavior from trajectory data (e.g., K2 removes CD in first step).

## Verification
- Confirm track-presence-check returns "disconnected" for all inspection pairs.
- Validate toggle rules align with trajectory observations (e.g., K2 removes CD when present).

## Constraints / Guardrails
- Only applies to initial map state relationships.
- Assumes inspection pairs are AB, CD, or BE.
- Does not handle indirect connections or dynamic state changes beyond single button press.

## Output
- Pre-press relationship classification (disconnected for all inspection pairs)
- Toggle action for each button (add/remove corresponding track)
