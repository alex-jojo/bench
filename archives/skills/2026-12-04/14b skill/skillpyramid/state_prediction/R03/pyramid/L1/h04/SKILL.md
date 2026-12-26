---
name: state-prediction-r03-h04
description: |
  Skill for Instance
---

# Button Press Outcome Prediction (H04)

## Purpose
Predict the track map after a button press (K1, K2, K3) by delegating state-dependent toggle logic to a shared mechanism.

## When to Use
When analyzing button press outcomes in H04, where each button (K1, K2, K3) affects tracks connected to its assigned inspection pair (AB, CD, BE) based on the pre-press relationship between the pair's stations.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks).
- Pre-press relationship classification (direct, indirect, disconnected) for the inspection pair (AB, CD, or BE) assigned to the pressed button.

## Workflow
1. Identify the inspection pair assigned to the pressed button:  
   - K1 → AB  
   - K2 → CD  
   - K3 → BE  
2. Determine the pre-press relationship between the inspection pair's stations.  
3. [reuse skill: button-toggle-state-dependent-track | when: button press | provides: state-based track toggle]  
4. Apply the resulting track modification (addition or removal) to the map.  

## Verification
- Confirm the inspection pair matches the pressed button (K1/AB, K2/CD, K3/BE).  
- Validate the pre-press relationship classification (direct/indirect/disconnected).  
- Ensure the track modification aligns with the shared toggle logic.  

## Constraints / Guardrails
- Does not handle edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected).  
- Relies on the shared skill to resolve state-dependent track selection.  

## Output
A predicted track map after the button press, with one track modified according to the pre-press relationship between the inspection pair's stations.
