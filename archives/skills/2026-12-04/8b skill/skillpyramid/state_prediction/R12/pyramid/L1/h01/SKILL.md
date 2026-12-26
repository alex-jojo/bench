---
name: state-prediction-r12-h01
description: |
  Predicts station relationships after button presses by reusing track-relationship-checker for connectivity analysis
---

## Purpose
Predict station relationships (direct/indirect/disconnected) after button presses by leveraging track relationship analysis.

## When to Use  
- When assessing station connectivity before a button press  
- When determining the effect of track toggles on station relationships  

## Inputs / Expected Context  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Button action (toggle track between inspected stations)  

## Workflow  
1. [reuse skill: track-relationship-checker | when: evaluating station connectivity | provides: direct/indirect/disconnected classification]  
2. Apply button press effect: toggle the track between the inspected stations  
3. Re-evaluate relationship using the same checker skill post-toggling  

## Verification  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

## Constraints / Guardrails  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  

## Output  
- "direct" if the track exists  
- "indirect" if connected via other tracks  
- "disconnected" if no route exists
