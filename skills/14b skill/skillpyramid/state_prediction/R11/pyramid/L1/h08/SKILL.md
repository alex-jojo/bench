---
name: state-prediction-r11-h08
description: |
  Skill: Toggle Inspection Pair Track with H08 Trajectory Rules
---

# Toggle Inspection Pair Track with H08 Trajectory Rules

## Purpose
Delegate track toggling for inspection pairs (AB, CD, BE) to a shared atomic operation while enforcing H08-specific validation rules after the toggle.

## When to Use
When a button press (K1, K2, K3) targets an inspection pair and requires toggling the direct track between its assigned stations, specifically under H08 trajectory constraints.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)
- H08-specific step constraints (e.g., K1 removes AB when direct; K3 removes BE when direct)

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press for inspection pair | provides: toggle track presence/absence]
3. Apply H08-specific validation:
   - For K1: Ensure AB is removed if direct (step 3)
   - For K3: Ensure BE is removed if direct (step 8)

## Verification
Confirm track state flip for the inspection pair's stations and validate against H08-specific expectations (e.g., K1 step 3 and K3 step 8 constraints).

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations.
- Requires explicit handling of H08-specific edge cases not covered by the shared operation.
- Assumes the same button and relationship always select the same edit.

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence, with H08 trajectory-specific validation applied.
