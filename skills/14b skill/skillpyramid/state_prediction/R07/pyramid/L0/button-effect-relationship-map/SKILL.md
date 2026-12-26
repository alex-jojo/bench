---
name: button-effect-relationship-map
description: |
  Determines track edits based on button press and pre-press inspection pair relationship
---

# Button-Effect-Relationship Map

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## When to Use
When analyzing a button press in a track network with known inspection pair relationships (direct, indirect, disconnected).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, K3)
- Inspection pair relationship state (direct/indirect/disconnected) for the button's assigned pair

## Workflow
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Determine the pre-press relationship state of the inspection pair
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K2 removes CD when direct)
   - **Indirect**: Remove a track in the indirect path (e.g., K2 removes AD when CD is indirect)
   - **Disconnected**: Add a track to create an indirect connection (e.g., K2 adds BE when CD is disconnected)
4. For K3, when disconnected, add a track connecting one station in the pair to another (e.g., DE for BE)
5. For K1, when disconnected, add a track connecting A to another station (e.g., AC)

## Verification
Confirm the edit aligns with the inspection pair's pre-press relationship state and matches known patterns for the button.

## Constraints / Guardrails
- Exact track targets may vary based on context (e.g., K1 adds CE or AC depending on state)
- Rules for indirect relationships may involve removing tracks not directly in the inspection pair
- Disconnected states typically require adding tracks to create indirect connectivity

## Output
A precise track modification (add/remove) instruction based on the button and relationship state
