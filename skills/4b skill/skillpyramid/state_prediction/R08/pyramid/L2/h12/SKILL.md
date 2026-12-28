---
name: state-prediction-r08-h12
description: |
  Analyzes inspection pairs to determine track edits based on pre-press relationships, using the relationship-analyzer skill for relationship assessment.
---

# State Prediction - H12

## Purpose
Applies track edits for inspection pairs by analyzing their pre-press relationships using the relationship-analyzer skill.

## When to Use
When processing button presses for inspection pairs (e.g., K2: CD, K3: BE) to determine track modifications based on current map state.

## Inputs / Expected Context
- Inspection pair (e.g., CD, BE)
- Pre-press track map state
- Relationship-analyzer skill for relationship assessment

## Workflow
1. For inspection pair CD:
   [reuse skill: relationship-analyzer | when: inspection pair is CD | provides: pre-press relationship and edit rule]
   - If relationship is indirect (stations connected via B), remove track BC.
2. For inspection pair BE:
   [reuse skill: remove-direct-track | when: relationship between B and E is direct | provides: removes track between B and E]
3. Apply edits to update track map while preserving other modifications.

## Verification
Confirm track modifications align with pre-press relationship analysis and edit rules.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Preserves other track modifications from other inspection pairs.
- Assumes track existence for direct relationship processing.

## Output
Updated track map with applied edits for specified inspection pairs.
