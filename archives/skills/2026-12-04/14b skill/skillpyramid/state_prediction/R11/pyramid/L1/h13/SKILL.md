---
name: state-prediction-r11-h13
description: |
  Skill: Button Press Effects on Track Modifications with Reuse
---

# Button Press Effects on Track Modifications

## Purpose
Apply button press effects to toggle tracks between inspection pairs (AB, CD, or BE) using a reusable atomic operation.

## When to Use
When a button press is performed for any of the inspection pairs (K1, K2, K3) and the goal is to flip the track's state between the assigned stations.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track presence between inspection pair]
3. Verify that the track between the inspection pair's stations has been flipped (removed if present, added if absent).

## Verification
Confirm that the track between the inspection pair's stations has been toggled (removed if present, added if absent).

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations.
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit.

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence in the current state.
