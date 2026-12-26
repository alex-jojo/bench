---
name: state-prediction-r05-h18
description: |
  Skill: Button Press Effects Based on Trajectory Observations (Revised)
---

# Button Press Effects Based on Trajectory Observations (Revised)

## Purpose
Apply button press effects to the inspection pair assigned to the button using the shared `toggle-inspection-pair-track` capability.

## When to Use
When a button press is made for an inspection pair (AB/CD/BE) in trajectory H18, and the goal is to modify the track between those stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE).
2. [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle track between inspection pair based on relationship state]
3. Update the track map based on the shared skill's output.

## Verification
- Confirm the shared skill was executed successfully.
- Verify the track map reflects the toggled state for the inspection pair (removed if direct, added if indirect/disconnected).

## Constraints / Guardrails
- Relies on the correctness of the `toggle-inspection-pair-track` skill.
- Assumes inspection pair-button mappings are accurate.
- Does not handle edge cases outside the shared skill's scope.

## Output
- Updated track map with inspection pair's track toggled based on relationship state.
