---
name: state-prediction-r10-h16
description: |
  Skill: Button Effects and Relationship Classification with Track Presence Check
---

## Purpose
Classifies button press effects and pre-press relationships using track presence checks to determine direct, disconnected, or indirect station connections.

## When to Use
When evaluating button press effects (K1, K2, K3) and pre-press relationships for inspection pairs (AB, CD, BE) based on initial track presence.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (AB, CD, BE)
- Button action (K1, K2, K3)

## Workflow
1. [reuse skill: track-presence-check | when: checking initial track presence for inspection pairs | provides: determines if the inspection pair's track exists in the initial map state]
2. Use the result from step 1 to classify the pre-press relationship:
   - If "direct" → classify as **direct**.
   - If "disconnected" → classify as **disconnected**.
   - Indirect relationships are not applicable here, as the initial state lacks connecting tracks for AB, CD, or BE.
3. Apply button-specific rules based on the classification:
   - **K1 (AB):** Adds the track **BD** if disconnected, removes **BD** if direct.
   - **K2 (CD):** Removes the track **CD** if direct, adds **CD** if disconnected.
   - **K3 (BE):** Removes the track **BE** if direct, adds **BE** if disconnected.

## Verification
- Confirm track-presence-check correctly identifies "disconnected" for AB, CD, BE in the initial state.
- Validate button effects (e.g., K1 adds BD, K2 removes CD, K3 removes BE) align with observed trajectories.

## Constraints / Guardrails
- Relies on track-presence-check for initial state classification.
- Assumes button effects follow documented patterns (e.g., K1 adds BD, K2 removes CD).
- Does not handle indirect relationships or dynamic changes beyond initial state.

## Output
- Pre-press relationship classification (direct/disconnected for inspection pairs).
- Post-press track modifications based on button rules.
