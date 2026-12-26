---
name: state-prediction-r05-h15
description: |
  Skill for Trajectory H15 with shared track-toggle capability
---

# Skill for Trajectory H15

## Purpose
Execute button press actions for inspection pairs (AB/CD/BE) by delegating track modification logic to the toggle-inspection-pair-track skill, which adapts to station relationship states.

## When to Use
When processing button presses for inspection pairs in trajectory H15, particularly when relationship states (direct/indirect/disconnected) require dynamic track modifications.

## Inputs / Expected Context
- Current track map state
- Button press action (K1/K2/K3) mapping to inspection pairs (AB/CD/BE)
- Relationship classification of the inspection pair stations

## Workflow
1. Identify the button press and its assigned inspection pair (AB/CD/BE)
2. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]
3. Apply the resulting track modification to the map state
4. Verify consistency with the inspection pair's relationship state

## Verification
- Confirm the toggle-inspection-pair-track skill correctly modified the track state
- Validate that disconnected/indirect states received appropriate track additions
- Note discrepancies where button presses affected unrelated tracks (e.g., K1 altering AC/DE)

## Constraints / Guardrails
- This skill relies on the toggle-inspection-pair-track implementation for core logic
- Does not resolve edge cases where button presses modify tracks outside assigned pairs
- Preserves original observations about inconsistent behavior in specific steps (e.g., K2 in step 6)

## Output
- Updated track map with inspection pair tracks modified according to relationship state
- Documentation of unresolved cases where button behavior deviates from expected patterns
