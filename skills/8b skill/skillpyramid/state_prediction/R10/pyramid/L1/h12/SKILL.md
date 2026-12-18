---
name: button-effects-with-track-presence-check
description: |
  Applies button press rules based on pre-press track presence determined by track-presence-check
---

## Purpose
Applies button press rules based on pre-press track presence determined by track-presence-check.

## When to Use
When evaluating button effects (K1, K2, K3) based on the initial track presence of inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, or BE)
- Button action (K1, K2, or K3)

## Workflow
1. [reuse skill: track-presence-check | when: initial state | provides: direct/disconnected classification]
2. Apply button-specific rules:
   - **K1 (AB):** Toggle AB (add if absent, remove if present)
   - **K2 (CD):** Remove CD (always removes the track)
   - **K3 (BE):** Add BE (always adds the track)
3. Document observed behavior from trajectory data (e.g., K2 removes CD in first step)

## Verification
- Confirm track-presence-check returns "disconnected" for all inspection pairs
- Validate button effects align with trajectory observations (e.g., K2 removes CD when present)

## Constraints / Guardrails
- Only applies to initial map state relationships
- Assumes inspection pairs are AB, CD, or BE
- Does not handle indirect connections or dynamic state changes beyond single button press

## Output
- Pre-press relationship classification (disconnected for all inspection pairs)
- Toggle action for each button (add/remove corresponding track)
