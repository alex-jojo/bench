---
name: state-prediction-r05-h08
description: |
  **Skill:** Execute button press actions for inspection pairs (K1/K2/K3) with relationship-state-aware track toggling
---

# State Prediction H08 - Button Press Execution with Relationship Checks

## Purpose
Execute button press actions for inspection pairs (K1/K2/K3) while delegating track toggling to the shared `toggle-inspection-pair-track` skill.

## When to Use
When processing button presses in trajectory H08, specifically:
- K2 (CD) press requiring connectivity checks between C/D
- K3 (BE) press when B/E are disconnected
- K1 (AB) press when A/B are directly connected

## Inputs / Expected Context
- Current track map state
- Button press event (K1/K2/K3)
- Pre-press relationship classification of the inspection pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggle based on relationship state]
2. For K2 (CD) presses:
   - Execute toggle operation through reuse reference
3. For K3 (BE) presses:
   - Execute toggle operation through reuse reference
4. For K1 (AB) presses:
   - Execute toggle operation through reuse reference

## Verification
- Confirm toggle-inspection-pair-track was called with correct inspection pair
- Verify track modifications match H08 trajectory examples:
  - H08-1: C/D disconnected → AE removed
  - H08-4: C/D indirect → BC added
  - H08-2: B/E disconnected → CE added
  - H08-3: A/B direct → DE added

## Constraints / Guardrails
- Limited to trajectory H08-specific button press scenarios
- Assumes relationship classification is already determined
- Does not handle generalization beyond H08 examples
- Unresolved: Whether K2's AE removal in H08-1 is context-specific or general rule

## Output
- Updated track map with button-press-induced changes as per H08 trajectory
- Confirmation of relationship-state-aware toggle execution via shared atomic skill
