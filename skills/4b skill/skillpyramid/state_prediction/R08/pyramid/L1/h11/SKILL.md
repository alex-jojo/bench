---
name: state-prediction-r08-h11
description: |
  Predicts button presses based on pre-press relationships of inspection pairs, using a reusable relationship-analyzer for track edits.
---

# State Prediction (r08-h11)

## Purpose
Determines button actions for inspection pairs based on pre-press track relationships, leveraging a reusable relationship-analyzer for track edits.

## When to Use
When evaluating pre-press relationships for K1 (AB), K2 (CD), and K3 (BE) inspection pairs.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Current action budget

## Workflow
1. Analyze pre-press relationship for each inspection pair:
   - **K1 (AB):** 
     - [reuse skill: relationship-analyzer | when: inspecting inspection pair AB | provides: determine relationship and apply edit]
   - **K2 (CD):** 
     - [reuse skill: relationship-analyzer | when: inspecting inspection pair CD | provides: determine relationship and apply edit]
   - **K3 (BE):** 
     - [reuse skill: relationship-analyzer | when: inspecting inspection pair BE | provides: determine relationship and apply edit]
2. Execute button press based on relationship type and action budget.
3. Update track map and verify goal progress.

## Verification
- Confirm track modifications align with relationship-analyzer's output.
- Check if goal tracks (AB, AE, BC, CD, CE, DE) are achieved within budget.
- Validate that non-inspection-pair edits (e.g., AD) align with observed trajectory.

## Constraints / Guardrails
- Only applies to inspection pairs K1, K2, K3.
- Preserves non-inspection-pair edits (e.g., AD removal in step 2).
- Assumes track existence in pre-press state for direct relationship checks.

## Output
Button action (add/remove) for each inspection pair, updated track map, and progress toward the goal.
