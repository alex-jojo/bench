---
name: state-prediction-r08-h12
description: |
  Skill for Instance H12 with shared toggle logic
---

# Skill for Instance H12

## Purpose
Predict track map changes after a button press, leveraging the shared toggle logic for inspection pairs.

## When to Use
When analyzing button presses (K1, K2, K3) and their effects on track maps, particularly for the inspection pairs AB, CD, and BE.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping (AB, CD, BE)
- Connectivity status of the inspection pair (direct, indirect, disconnected)

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]
2. For K1 (AB): Apply the shared toggle logic to determine AB track changes.
3. For K2 (CD) and K3 (BE): Note that observed effects (e.g., K2 adding AC, K3 adding CD) do not align with the shared toggle pattern and remain unresolved.

## Verification
- Confirm AB track toggles correctly via the shared logic.
- Document inconsistencies for K2 and K3 as unresolved cases.

## Constraints / Guardrails
- K1 behavior is strictly governed by the shared toggle logic.
- K2 and K3 anomalies (e.g., adding unrelated tracks) are explicitly noted as unverified.
- This skill preserves the original trajectory's edge cases and data inconsistencies.

## Output
- Track map state after button press, with AB changes governed by the shared logic and K2/K3 effects marked as unresolved.
