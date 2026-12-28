---
name: state-prediction-r12-h20
description: |
  **Skill Output:**
---

**Skill Output:**

The skill identifies that pressing button `K1` (AB) adds/removed tracks based on pre-press relationships, while K2 (CD) and K3 (BE) follow consistent rules. It delegates track edits to the `button-press-track-edit` skill for relationship-driven adjustments.

# State Prediction R12 H20

## Purpose
Predicts track map changes after button presses by delegating to a reusable track-editing mechanism based on pre-press station relationships.

## When to Use
When analyzing button press effects on track connectivity for inspection pairs (AB, CD, BE) based on their pre-press relationship (direct/indirect/disconnected).

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each button press (K1-AB, K2-CD, K3-BE):
   [reuse skill: button-press-track-edit | when: pre-press relationship | provides: track edit]
2. Observe resulting track map state after edits.
3. Record outcomes based on whether the goal state is achieved within the action budget.

## Verification
Check if the track map state reflects the desired connectivity after edits, confirmed via the button-press-track-edit skill's output.

## Constraints / Guardrails
- Edits must follow the `button-press-track-edit` skill's rules for relationship-driven track adjustments.
- No manual overrides allowed; all edits are delegated to the reusable skill.
- The skill retains unique trajectory context but shares core mechanism of relationship-driven track edits.

## Output
Modified track map state with applied track edits based on pre-press relationships, validated through the button-press-track-edit skill.
