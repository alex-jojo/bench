---
name: state-prediction-r12-h05
description: |
  Skill for Instance H05 with CD track toggle reuse
---

# Skill for Instance H05

## Purpose
Predict track modifications from K3 (BE) button presses based on BE's pre-press relationship state (direct/indirect/disconnected).

## When to Use
When executing trajectory steps involving K3 (BE) button presses in instance H05.

## Inputs / Expected Context
- Current track map state
- Relationship classification of BE (direct/indirect/disconnected)
- [reuse skill: toggle-cd-track-based-on-relationship | when: K2 button press | provides: CD track toggle]

## Workflow
1. Check if BE is direct (track exists):
   - If true, add AD to the map
2. Check if BE is indirect (connected via other stations):
   - If true, remove BE and CE from the map
3. Check if BE is disconnected (no route):
   - If true, add BD to the map
4. For K2 button presses, reuse the toggle-cd-track-based-on-relationship skill to handle CD track modifications

## Verification
Confirm that:
- AD is added when BE is direct
- BE and CE are removed when BE is indirect
- BD is added when BE is disconnected
- CD track is toggled appropriately for K2 presses via reuse

## Constraints / Guardrails
- Only affects tracks AD, BE, CE, BD based on BE's relationship
- CD track modifications are delegated to the toggle-cd-track-based-on-relationship skill
- Does not modify other tracks or relationships

## Output
Map with AD/BE/CE/BD tracks modified according to BE's pre-press relationship state and CD track toggled via reuse
