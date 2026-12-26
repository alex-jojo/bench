---
name: track-toggle-by-inspection-pair
description: |
  A high-level skill that manages track states by toggling tracks associated with predefined inspection pairs (AB, CD, BE) based on button presses, ensuring consistent state management across varying track configurations.
---

# Track Toggle by Inspection Pair

## Purpose
Provides a unified framework for toggling track presence between stations in inspection pairs (AB, CD, BE) via button presses, ensuring consistent state management across varying track configurations.

## When to Use
- When a button press is associated with an inspection pair (K1: AB, K2: CD, K3: BE).  
- When track states need to be dynamically adjusted based on inspection pair mappings.  
- When verifying the relationship (direct/indirect/disconnected) between stations before and after a toggle.

## Inputs / Expected Context
- A button press linked to an inspection pair (e.g., K1, K2, K3).  
- Current track state (presence/absence) of the inspection pair’s stations.  
- Station relationships (direct/indirect/disconnected) before the toggle.  

## Workflow
1. **Identify the inspection pair** associated with the button press (e.g., AB for K1).  
2. **Toggle the track** between the pair’s stations:  
   - If the track is present, remove it.  
   - If the track is absent, add it.  
3. **Classify the relationship** between the pair’s stations based on the updated track state:  
   - **Direct**: Track is present.  
   - **Indirect**: Track is absent but stations are connected via other tracks.  
   - **Disconnected**: No route connects the stations.  
4. **Update the track map** and verify the new state against the goal configuration.  

## Verification
- Confirm that the toggle action (add/remove) aligns with the inspection pair’s expected effect.  
- Validate that the relationship classification (direct/indirect/disconnected) matches the updated track state.  
- Ensure the goal state is achieved within the action budget.  

## Constraints / Guardrails
- The same button and inspection pair always select the same track for toggling.  
- Track toggles depend strictly on the current state of the inspection pair’s track.  
- Unresolved anomalies (e.g., unintended track additions) require further validation.  

## Output
- Updated track map reflecting the toggled state of the inspection pair’s track.  
- Classification of the pair’s stations (direct/indirect/disconnected) after the toggle.  
- Confirmation of goal state achievement or unresolved inconsistencies.
