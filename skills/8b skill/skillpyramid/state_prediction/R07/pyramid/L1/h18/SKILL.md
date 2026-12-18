---
name: state-prediction-r07-h18
description: |
  Determines the edit action for a button press by analyzing the inspection pair's pre-press relationship and applying a reusable toggle operation.
---

## Purpose
Determines the edit action for a button press by analyzing the inspection pair's pre-press relationship and applying a reusable toggle operation.

## When to Use
When a button press is made, and the inspection pair is known. The inspection pair defines the track to toggle based on the current map state.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current state of the map (track presence)

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).  
2. Check the pre-press relationship (direct/indirect/disconnected) for the inspection pair.  
3. [reuse skill: toggle-inspection-pair-track | when: inspection pair is known | provides: deterministic track toggle]  
4. Update the map state to reflect the toggled track.  

## Verification
- Confirm that the toggle operation affects only the inspection pair's track.  
- Ensure the pre-press relationship is correctly analyzed before applying the toggle.  

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.  

## Output
The updated map state with the toggled track between the inspection pair stations.
