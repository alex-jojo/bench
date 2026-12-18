---
name: state-prediction-r07-h15
description: |
  Determines pre-press relationships for inspection pairs by reusing the toggle-inspection-pair-track skill to evaluate track presence.
---

# Button Effects and Pre-Press Relationships

## Purpose
Determines the pre-press relationship (direct, indirect, or disconnected) for each inspection pair by evaluating track presence using the toggle-inspection-pair-track skill.

## When to Use
When analyzing button effects and pre-press states for inspection pairs (K1: AB, K2: CD, K3: BE). This skill delegates track toggling to a reusable atomic skill.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current map state (track presence/absence)
- Button press action

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: inspection pair known | provides: track toggle]  
2. Check the current presence of the inspection pair's track in the map state.  
3. Classify the pre-press relationship:  
   - **Direct**: Track exists (e.g., AB is present).  
   - **Disconnected**: Track does not exist (e.g., AB is absent).  
   - **Indirect**: No direct track, but stations are connected via other routes.  

## Verification
- Confirm the pre-press relationship matches the track's presence/absence.  
- Ensure no unintended modifications to other tracks.

## Constraints / Guardrails
- Only evaluates the inspection pair's track.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.

## Output
The pre-press relationship (direct, indirect, or disconnected) for the inspection pair's stations.
