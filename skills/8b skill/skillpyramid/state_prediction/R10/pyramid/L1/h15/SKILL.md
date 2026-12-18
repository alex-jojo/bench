---
name: state-prediction-r10-h15
description: |
  Skill: Button Effects and Inspection Pair Relationships with Track Presence Check
---

## Purpose
Determines button effects based on inspection pair relationships, using track presence checks to classify pre-press states.

## When to Use
When evaluating button press effects for inspection pairs (AB, CD, BE) with initial track presence validation.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: evaluating initial state | provides: direct/disconnected classification]
   - Classify AB, CD, BE as "disconnected" (initial tracks lack these)
2. Apply button-specific rules:
   - **K1 (AB):** Adds track AB if disconnected, removes if direct
   - **K2 (CD):** Removes track CD if direct, adds if disconnected
   - **K3 (BE):** Adds track BE if disconnected, removes if direct
3. Document observed behavior from trajectory data (e.g., K2 removes CD in step 1)

## Verification
- Confirm track-presence-check identifies AB, CD, BE as "disconnected" in initial state
- Validate button effects align with observed trajectories (e.g., K1 adds AB, K2 removes CD)

## Constraints / Guardrails
- Relies on track-presence-check for initial state classification
- Assumes button effects follow documented patterns
- Does not handle indirect relationships or dynamic changes beyond initial state

## Output
- Pre-press relationship classification (disconnected for AB/CD/BE)
- Button action (add/remove corresponding track)
