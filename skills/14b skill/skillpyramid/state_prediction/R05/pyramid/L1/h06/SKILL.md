---
name: state-prediction-r05-h06
description: |
  Skill: Button Press Effects Based on Station Relationships (with shared toggle logic)
---

# Button Press Effects Based on Station Relationships

## Purpose
Execute button press actions that modify tracks between inspection pairs (AB/CD/BE) based on station relationship states, delegating core track toggling to a shared capability.

## When to Use
When a button press (K1/K2/K3) is made for an inspection pair, and the goal is to modify tracks between the pair's stations according to their connectivity state.

## Inputs / Expected Context
- Current track map state
- Button press (K1/K2/K3) indicating inspection pair (AB/CD/BE)
- Relationship classification of the pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the button press (AB/CD/BE)
2. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggle based on relationship state]
3. For unresolved edge cases:
   - If K1 is pressed when A/B are directly connected, verify the action doesn't remove AB but may affect unrelated tracks (e.g., DE in H06 step 7)
   - If K2 is pressed when C/D are disconnected, confirm CD is added (untested)
   - If K2 is pressed when C/D are indirectly connected, verify intermediate track addition (e.g., BC in H06 step 2)

## Verification
- Confirm the track toggle was executed via the shared capability
- For unresolved cases, validate specific observed outcomes from trajectory H06:
  - K1 with direct AB connection may add DE instead of removing AB
  - K2 with disconnected C/D should add CD (untested)
  - K2 with indirect C/D may add BC (as in H06 step 2)

## Constraints / Guardrails
- This skill relies on the shared toggle capability for core logic
- Unresolved edge cases require explicit validation of observed outcomes
- Does not handle button presses affecting unrelated tracks (e.g., K2 removing AE in H06 step 5)

## Output
- Updated track map with inspection pair's track toggled based on relationship state
- Documentation of unresolved edge cases with observed outcomes
