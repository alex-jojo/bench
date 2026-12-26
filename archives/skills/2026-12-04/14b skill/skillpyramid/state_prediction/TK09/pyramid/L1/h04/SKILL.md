---
name: state-prediction-tk09-h04
description: |
  Provisional Skill for Valve Actions with Shared Comparison Logic
---

# Provisional Skill for Valve Actions

## Purpose
Apply valve-specific water level changes by reusing standardized comparison logic while retaining trajectory-specific effect rules from Trajectory H04.

## When to Use
When executing valve actions (V1/V2/V3) with known effect rules for specific tank comparison states (LOW, EQUAL, HIGH) as observed in Trajectory H04.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH) from Trajectory H04

## Workflow
1. Identify the valve and its assigned tanks:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. [reuse skill: valve-comparison-effect-determination | when: valve opened and comparison state determined | provides: updated water levels]
3. Return the resulting levels [A, B, C, D] after applying the valve's effect based on tank comparisons

## Verification
- Confirm the correct tanks were compared for the opened valve
- Ensure the shared skill applied the correct delta changes from the predefined rules in Trajectory H04
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules must be explicitly defined for each valve and comparison state (only LOW cases are validated in this skill)

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons
