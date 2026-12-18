---
name: button-press-relationship-check
description: |
  Determines the pre-press relationship of an inspection pair and applies button press effects using track presence and connectivity checks
---

# Button Press Relationship Check

## Purpose
Classifies the pre-press relationship (direct/indirect/disconnected) between stations and applies button press effects by toggling the inspection pair's track.

## When to Use
- Before pressing a button to evaluate the pre-press relationship of an inspection pair
- When determining track modifications based on button actions

## Inputs / Expected Context
- Current set of tracks on the map
- Inspection pair (e.g., "CD") associated with the button press
- Button action (e.g., K1, K2, K3) defining the track to toggle

## Workflow
1. **Pre-Press Relationship Check:**  
   [reuse skill: track-presence-connectivity-check | when: checking pre-press relationship | provides: track relationship classification]  
   Classifies the inspection pair's relationship (direct, indirect, disconnected) based on current track presence and connectivity.  

2. **Button Press Execution:**  
   - Toggle the track corresponding to the inspection pair (e.g., K2 toggles CD).  
   - Maintain all other tracks unchanged.  

3. **Post-Press Verification:**  
   Confirm the edit was applied and check if the goal state is achieved within the action budget.  

## Verification
- Validate the relationship classification matches the actual track state and connectivity.  
- Confirm the toggle operation affects only the inspection pair's track as defined by the button's inspection pair.  

## Constraints / Guardrails
- Assumes the inspection pair directly dictates the track toggled by the button.  
- Does not account for contextual dependencies beyond the inspection pair's defined track.  
- Relies on the track-presence-connectivity-check skill for accurate relationship classification.  

## Output
- Relationship classification ("direct", "indirect", "disconnected")  
- Confirmation of track toggle operation
