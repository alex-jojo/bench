---
name: button-action-relationship-based-abstract-pattern
description: |
  High-level schema for predicting track modifications based on inspection pair relationships, with delegation to specific button/relationship rules.
---

# Button Action Based on Inspection Pair Relationship Pattern

## Purpose
Define a generalized framework for determining track modifications from button presses by evaluating the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair and delegating to lower-level skills for specific implementations.

## When to Use
When analyzing how button presses modify tracks in a system where inspection pairs (AB, CD, BE) dictate the type of edit (add/remove/peripheral adjustment) based on connectivity state.

## Inputs / Expected Context
- Current track map state
- Button press (K1, K2, K3) with its assigned inspection pair
- Pre-press relationship between the inspection pair's stations (direct, indirect, disconnected)

## Workflow
1. **Evaluate the pre-press relationship** between the inspection pair's stations:
   - **Direct**: A direct track exists between the stations.
   - **Indirect**: Stations are connected via other stations but no direct track exists.
   - **Disconnected**: No path exists between the stations.

2. **Apply relationship-based modification rules**:
   - **Direct**: Remove the inspection pair's track (K2, K3) or modify peripheral tracks (K1).
   - **Disconnected**: Add the inspection pair's track (K1, K2) or add peripheral tracks (K3).
   - **Indirect**: Modify peripheral tracks to adjust connectivity (e.g., remove indirect path tracks, add new connections).

3. **Delegate to lower-level skills** for specific button/relationship combinations:
   - [reuse skill: state-prediction-r04-h01 | when: K1 direct | provides: add CE]
   - [reuse skill: state-prediction-r04-h02 | when: K2 indirect | provides: remove BD]
   - [reuse skill: state-prediction-r04-h03 | when: K3 direct | provides: remove BE]
   - [reuse skill: state-prediction-r04-h04 | when: K1 disconnected | provides: add AB]
   - [reuse skill: state-prediction-r04-h05 | when: K2 disconnected | provides: add CD]
   - [reuse skill: state-prediction-r04-h06 | when: K3 disconnected | provides: add DE]
   - [reuse skill: state-prediction-r04-h07 | when: K1 indirect | provides: remove AD]
   - [reuse skill: state-prediction-r04-h08 | when: K2 direct | provides: remove AB]
   - [reuse skill: state-prediction-r04-h09 | when: K3 indirect | provides: add AC]
   - [reuse skill: state-prediction-r04-h10 | when: K1 disconnected | provides: add AB]
   - [reuse skill: state-prediction-r04-h11 | when: K2 indirect | provides: remove BD]
   - [reuse skill: state-prediction-r04-h12 | when: K3 disconnected | provides: add DE]
   - [reuse skill: state-prediction-r04-h13 | when: K2 indirect | provides: remove BD]
   - [reuse skill: state-prediction-r04-h14 | when: K1 disconnected | provides: remove AD]
   - [reuse skill: state-prediction-r04-h15 | when: K2 direct | provides: remove CD]
   - [reuse skill: state-prediction-r04-h16 | when: K3 indirect | provides: add AC]
   - [reuse skill: state-prediction-r04-h17 | when: K1 indirect | provides: add AB]
   - [reuse skill: state-prediction-r04-h18 | when: K2 disconnected | provides: add CD]
   - [reuse skill: state-prediction-r04-h19 | when: K3 disconnected | provides: add DE]
   - [reuse skill: state-prediction-r04-h20 | when: K1 indirect | provides: add AB]

## Verification
- Confirm the pre-press relationship matches the observed state.
- Validate that the modification aligns with the relationship-based rule (e.g., direct → removal, disconnected → addition).
- Ensure peripheral adjustments for indirect relationships are contextually valid.

## Constraints / Guardrails
- Actions depend strictly on the inspection pair's relationship.
- Peripheral track modifications for indirect relationships may vary based on map configuration.
- No rule applies if the inspection pair is not defined for the button.

## Output
A generalized framework for predicting track edits based on inspection pair relationships, with specific implementations handled by lower-level skills.
