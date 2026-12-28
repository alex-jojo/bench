---
name: state-prediction-r12-h02
description: |
  **Skill Output:**
---

**Skill Output:**

Applies button press edits to adjust track connectivity based on pre-press relationship for inspection pairs (AB, CD, BE). Uses reusable relation logic to modify track maps for state prediction.

# State Prediction - Button Press Track Edit

## Purpose
Executes track modifications for button presses based on pre-press relationship of inspection pairs using reusable relation logic.

## When to Use
When processing button presses (K1-AB, K2-CD, K3-BE) that require adjusting track connectivity based on current state relationships.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Identify inspection pair and its pre-press relationship (direct/indirect/disconnected).
2. [reuse skill: button-press-track-edit | when: inspection pair relationship | provides: track edit based on relationship]
3. Apply the returned track edit to the current map state.
4. Update the track map state with the modified connections.

## Verification
Confirm the track map state reflects the desired connectivity changes from the button press, validated through the pre-press relationship logic.

## Constraints / Guardrails
- Edits must follow the pre-press relationship rules for the inspection pair.
- No manual overrides allowed; edits are strictly based on relationship type.
- The edit must directly or indirectly connect the inspection pair stations as per the relationship.

## Output
Modified track map state with applied track edits based on the pre-press relationship of the inspection pair.
