---
name: track-modification-abstract-r03
description: |
  Abstract Pattern for Button-Driven Track Edits Based on Inspection Pair Relationships
---

# Abstract Pattern for Button-Driven Track Edits

## Purpose
Define a high-level schema for modifying tracks through button presses, where the action depends on the pre-press relationship (direct/indirect/disconnected) of the button's assigned inspection pair.

## When to Use
When executing a button press (K1-K3) in a track network, where the button's effect is determined by the connectivity state of its assigned inspection pair (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button press action (K1-K3)
- Inspection pair relationship status (direct/indirect/disconnected) for the button's assigned pair

## Workflow
1. Identify the button's assigned inspection pair (e.g., K1=AB, K2=CD, K3=BE).
2. Determine the pre-press relationship between the inspection pair's stations (direct, indirect, disconnected).
3. Apply the corresponding track modification based on the relationship:
   - **Direct**: Remove the inspection pair's track (if applicable).
   - **Indirect**: Remove a track from the existing indirect path.
   - **Disconnected**: Add a track connecting one of the pair's stations to another station in the network.
4. Ensure the modification aligns with the button-specific rules derived from lower-level skills.

## Verification
- Confirm the track modification matches the expected pattern for the button's inspection pair relationship.
- Validate that the action achieves the goal state (e.g., connectivity change, track removal/addition).

## Constraints / Guardrails
- The exact track to modify depends on the current network state and may require lower-level skill rules for specificity.
- This pattern does not define which specific track to add/remove, only the relationship-based logic for determining the edit type.

## Output
A generalized procedural framework for button-driven track modifications, which lower-level skills implement with specific rules for each button and relationship state.
