---
name: state-prediction-r12-h01
description: |
  Predicts track map modifications for button presses by analyzing pre-press station relationships.
---

# State Prediction R12 H01

## Purpose
Predicts track map changes for button presses by analyzing pre-press station relationships and delegating to a reusable track edit skill.

## When to Use
When evaluating track map changes resulting from button presses (K1-AB, K2-CD, K3-BE) based on pre-press station connectivity.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Identify the inspection pair associated with the button press (e.g., AB for K1).
2. [reuse skill: button-press-track-edit | when: pre-press relationship exists | provides: track edit based on relationship]
3. Update the track map state with the applied edit.

## Verification
Confirm that the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- The reused skill must handle all three inspection pairs (AB, CD, BE) uniformly.
- Edits must follow the rule: direct → remove track, indirect → add track, disconnected → connect.
- The reused skill must preserve the specific track editing logic from the original skill.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
