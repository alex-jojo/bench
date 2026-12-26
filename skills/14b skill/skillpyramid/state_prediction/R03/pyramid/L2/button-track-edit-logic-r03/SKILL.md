---
name: button-track-edit-logic-r03
description: |
  High-Level Pattern for Button-Driven Track Modifications Based on Inspection Pair Relationships
---

# Button-Track Edit Logic  

## Purpose  
Define a generalized schema for determining track modifications via button presses, where the action depends on the pre-press relationship (direct/indirect/disconnected) of the button's assigned inspection pair.  

## When to Use  
When executing a button press (K1-K3) in a track network, where the button's effect is determined by the connectivity state of its assigned inspection pair (AB, CD, BE).  

## Inputs / Expected Context  
- Current track map state  
- Button press action (K1-K3)  
- Inspection pair relationship status (direct/indirect/disconnected) for the button's assigned pair  

## Workflow  
1. Identify the button's assigned inspection pair (e.g., K1=AB, K2=CD, K3=BE).  
2. Determine the pre-press relationship between the inspection pair's stations (direct, indirect, disconnected).  
3. Apply the corresponding track modification:  
   - **Direct**: Remove the inspection pair's track (if applicable).  
   - **Indirect**: Remove a track from the existing indirect path.  
   - **Disconnected**: Add a track connecting one of the pair's stations to another station in the network.  
4. Use lower-level skills to execute the specific track modification (e.g., `state-prediction-r03-h01` for K3 removing BE when direct).  

## Verification  
- Confirm the track modification matches the expected pattern for the button's inspection pair relationship.  
- Validate that the action achieves the goal state (e.g., connectivity change, track removal/addition).  

## Constraints / Guardrails  
- The exact track to modify depends on the current network state and is defined by lower-level skills.  
- This pattern does not specify which track to add/remove, only the relationship-based logic for determining the edit type.  

## Output  
A generalized procedural framework for button-driven track modifications, which lower-level skills implement with specific rules for each button and relationship state.
