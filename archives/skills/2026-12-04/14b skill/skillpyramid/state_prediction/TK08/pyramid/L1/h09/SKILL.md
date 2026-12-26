---
name: state-prediction-tk08-h09
description: |
  Skill: Valve Action Based on Tank Comparison
---

# Valve Action Based on Tank Comparison

## Purpose
Apply valve-specific action rules to tank levels based on comparison state (HIGH/LOW/EQUAL) determined by `valve-comparison-logic`

## When to Use
After determining the comparison state for a valve using `valve-comparison-logic`, before applying level changes

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state (HIGH/LOW/EQUAL)]
2. Apply valve-specific action based on comparison state:
   - **HIGH**: Increase the right tank level by 1
   - **LOW**: Decrease the left tank level by 1
   - **EQUAL**: No change
3. Ensure no tank level goes below zero after adjustment

## Verification
Confirm that:
- HIGH comparisons result in right tank +1
- LOW comparisons result in left tank -1 (capped at 0)
- EQUAL comparisons result in no changes
- All adjustments are applied simultaneously

## Constraints / Guardrails
- Only applies to the specific tank pairs assigned to each valve
- Must be used after `valve-comparison-logic` determines the comparison state
- Tank levels cannot be negative after adjustment

## Output
Updated water levels [A, B, C, D] after applying valve action
