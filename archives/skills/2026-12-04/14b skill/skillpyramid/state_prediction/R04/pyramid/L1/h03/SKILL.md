---
name: state-prediction-r04-h03
description: |
  Skill for Button Actions in Trajectory H03 with track-toggle-inspection-pair reuse
---

# Button Actions in Trajectory H03

## Purpose
Execute button press actions for inspection pairs (AB/CD/BE) by toggling their tracks and applying trajectory-specific secondary modifications.

## When to Use
When processing button presses (K1, K2, K3) in trajectory H03, after evaluating the pre-press relationship state of the inspection pair.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB for K1, CD for K2, BE for K3)
- Relationship classification of the pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle assigned pair track based on relationship]
2. After toggle completion, apply trajectory-specific secondary modifications:
   - If K3 (BE) was pressed and BE was indirectly connected before the press, add track AC
   - If K2 (CD) was pressed and CD was disconnected before the press, remove track BD
   - If K1 (AB) was pressed and AB was disconnected before the press, remove track DE

## Verification
- Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press
- Verify secondary modifications if applicable:
  - AC added for K3 when BE was indirect
  - BD removed for K2 when CD was disconnected
  - DE removed for K1 when AB was disconnected

## Constraints / Guardrails
- Only applies secondary modifications explicitly documented in trajectory H03
- Assumes inspection pair relationship classification is accurate
- Does not handle secondary track modifications beyond AC/BD/DE cases
- Delegates core toggle logic to `track-toggle-inspection-pair` but retains trajectory-specific exceptions

## Output
Track between inspection pair is toggled based on pre-press relationship state, with trajectory-specific secondary modifications applied when conditions match
