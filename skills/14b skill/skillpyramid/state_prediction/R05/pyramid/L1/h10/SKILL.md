---
name: state-prediction-r05-h10
description: |
  Skill: Button Press Effects on Track Connections (Delegates to Toggle Inspection Pair Track)
---

# Button Press Effects on Track Connections

## Purpose
Handle button press effects by delegating track toggling to the `toggle-inspection-pair-track` skill, which manages changes based on station relationship states.

## When to Use
When a button press occurs for inspection pairs AB (K1), CD (K2), or BE (K3), and the goal is to modify track connections between those stations according to their current relationship state.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Relationship classification of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair assigned to the pressed button:
   - K1 → AB
   - K2 → CD
   - K3 → BE
2. [reuse skill: toggle-inspection-pair-track | when: button press detected | provides: track toggling based on relationship state]
3. Verify the updated track map reflects the toggle (track removed if direct, added if indirect/disconnected).

## Verification
- Confirm the `toggle-inspection-pair-track` skill was invoked with the correct inspection pair and relationship state.
- Validate the track map shows the expected change (removal or addition) between the inspection pair's stations.

## Constraints / Guardrails
- Assumes the inspection pair mapping (K1=AB, K2=CD, K3=BE) is correct.
- Relies on `toggle-inspection-pair-track` to resolve ambiguities in indirect/disconnected state handling.
- Does not handle edge cases where button presses affect unrelated tracks.

## Output
- Updated track map with inspection pair's track toggled via `toggle-inspection-pair-track` skill execution.
