---
name: state-prediction-r04-h14
description: |
  Determines station pair relationships before button presses by reusing track-relationship-classifier
---

### Skill: Track Toggle Classification with Reuse  
**Rule:** Before pressing a button, classify the assigned pair using the track-relationship-classifier. The classification determines the relationship as **direct**, **indirect**, or **disconnected** based on the current track state and connectivity.  
**Applicability:** Valid when the button's effect is consistent (as observed in the trajectory).  
**Unresolved Case:** If the track's presence is ambiguous (e.g., due to indirect connections), further steps may alter the classification.  
**Evidence:** Trajectory H14 shows K3 (BE) toggling BE's presence: removed (direct → disconnected) and added (disconnected → direct). K2 (CD) adds CD (disconnected → direct). K1 (AB) adds AB (disconnected → direct).  

**Note:** The trajectory's final step (K1 removing AB) implies AB was present before the press, but the after state excludes AB, suggesting a possible inconsistency in the data. This highlights the need to verify track states after each action.

[reuse skill: track-relationship-classifier | when: before button press | provides: track relationship classification]

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) before a button press by reusing the track-relationship-classifier skill.

## When to Use
- Before pressing a button to evaluate the relationship of its assigned pair
- When analyzing connectivity between stations in the current map state

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
1. **Invoke Classifier:** Use [reuse skill: track-relationship-classifier] to determine the relationship between the assigned pair.
2. **Classification Result:** Output **direct**, **indirect**, or **disconnected** based on the classifier's analysis.

## Verification
- Confirm track presence/absence matches inspection_pairs
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
