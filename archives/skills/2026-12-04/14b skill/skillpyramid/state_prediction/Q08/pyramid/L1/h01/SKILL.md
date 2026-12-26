---
name: state-prediction-q08-h01
description: |
  Provisional Skill for Instance Q08 using color-position inspection
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific key press rules for card rearrangement by delegating to the color-position-inspection-and-action skill, with explicit handling of untested configurations.

## When to Use
Use when determining key presses based on the spatial arrangement of the assigned color's cards, with predefined instance-specific rules for tested configurations.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Instance-specific rule definitions for tested configurations

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining key press actions | provides: action rule based on card configuration]
2. For untested configurations (e.g., K1 with split G cards or K3 with both B cards in right half):
   - Do not assume effects
   - Explicitly note the unresolved case
   - Avoid applying any action

## Verification
- Confirm the color-position-inspection-and-action skill correctly identified the card pair and configuration
- Verify that unresolved cases are explicitly noted and not acted upon
- Ensure only tested configurations trigger their defined actions

## Constraints / Guardrails
- Instance-specific rules must be defined externally for tested configurations
- Unresolved cases must be explicitly documented and avoided
- The same key/configuration combination must produce consistent results across instances

## Output
- A determined action for tested configurations, or explicit note of unresolved case for untested configurations
