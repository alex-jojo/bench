---
name: state-prediction-r12-h13
description: |
  Execute button actions (K1, K2, K3) with track modifications and CD toggle reuse
---

# Button Actions and Track Modifications with CD Toggle Reuse

## Purpose
Execute button press actions (K1, K2, K3) to modify tracks according to predefined rules, reusing the CD toggle logic for K2.

## When to Use
When handling button presses for K1, K2, or K3 in a track modification task involving stations A-E.

## Inputs / Expected Context
- Current track map state
- Relationship classification of stations (direct/indirect/disconnected)

## Workflow
1. **K1 (AB) Action**:
   - If the map lacks track AE, add it.
   - If track AB is present, remove it (toggle behavior).
   - If track AB is absent, add it (inconsistent behavior noted in observations).
2. **K2 (CD) Action**:
   [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: toggle CD track based on relationship]
3. **K3 (BE) Action**:
   - Add track AD regardless of current state (unrelated to BE inspection pair).

## Verification
- Confirm track modifications match expected behavior for each button press.
- Validate CD track toggling follows relationship state rules for K2.

## Constraints / Guardrails
- K1's behavior may vary between adding AE or toggling AB, violating consistent button-relationship mapping.
- K3 consistently adds AD despite being assigned to BE in inspection_pairs.
- Only K2's behavior is strictly defined by the shared CD toggle logic.

## Output
Modified track map reflecting button press actions, with CD track toggled based on relationship state for K2.
