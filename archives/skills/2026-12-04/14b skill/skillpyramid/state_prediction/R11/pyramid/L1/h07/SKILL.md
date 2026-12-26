---
name: state-prediction-r11-h07
description: |
  Skill: Button Press Effects on Track Connections (with shared toggle logic)
---

# Button Press Effects on Track Connections

## Purpose
Determine how button presses affect track connections by reusing a shared atomic operation for toggling direct inspection pair tracks.

## When to Use
When analyzing button press effects in trajectory H07 for K1 (AB), K2 (CD), or K3 (BE) presses, focusing on direct track toggling.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assignments (AB, CD, BE)

## Workflow
1. Identify the inspection pair assigned to the button (AB for K1, CD for K2, BE for K3).
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle direct track between inspection pair]
3. Confirm the track between the inspection pair's stations has been toggled (removed if present, added if absent).

## Verification
Validate that the direct track between the inspection pair's stations (AB, CD, or BE) has been flipped in the map state via the shared toggle operation.

## Constraints / Guardrails
- Only the direct track between the inspection pair's stations is toggled (not other tracks involving those stations).
- Assumes the same button and relationship always select the same edit.
- Relies on `track-toggle-inspection-pair` to handle the atomic toggle operation.

## Output
A track map with the direct inspection pair track (AB, CD, or BE) toggled based on its presence/absence, as determined by the shared operation.

## Unresolved Cases
- Historical data shows K3 may have affected tracks like CE or AE in H07 (e.g., step 1 and 4), but this conflicts with the shared toggle logic. These discrepancies are outside the scope of this skill, which strictly applies the shared operation to direct inspection pair tracks (BE for K3).
