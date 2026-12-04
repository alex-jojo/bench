---
name: state-prediction-q09-h16
description: |
  Provisional Skill for Instance Q09 with shared card-swapping operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply color-specific queue reconfiguration rules for K1/K2/K3, leveraging a shared operation for card position analysis

## When to Use
Triggered when inspecting queue states for specific color configurations under K1/K2/K3 presses

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R/B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: swap-cards-across-halves-based-on-color-position | when: color position analysis needed | provides: card repositioning based on spatial configuration]
2. For K1 (R) - BOTH_LEFT: Execute the referenced operation to apply configuration-specific repositioning
3. For K3 (G) - BOTH_LEFT: Execute the referenced operation to apply configuration-specific repositioning
4. For K2 (B) - SPLIT: Execute the referenced operation to apply configuration-specific repositioning
5. Verify results against specific rule patterns for each key-color combination

## Verification
Confirm that card positions have been modified according to the specific rule patterns for each key-color combination while using the shared operation for position analysis

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Requires specific rule implementations for each key-color combination
- Assumes queue maintains six distinct cards throughout the operation

## Output
Modified queue state with cards repositioned according to key-specific rules using the shared position analysis operation
