---
name: state-prediction-tk04-h01
description: |
  Valve Action Effects from Trajectory H01 using Tank Comparison Logic
---

# Valve Action Effects from Trajectory H01

## Purpose
Apply valve-specific water level changes based on observed patterns from trajectory H01, using a delegated tank comparison operation to determine effects.

## When to Use
When executing valve actions (V1, V2, or V3) and needing to apply level changes based on the specific rules observed in trajectory H01.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action required | provides: tank comparison state]
2. Interpret the resulting comparison state from the reuse skill, applying only the patterns confirmed by trajectory H01:
   - For V2 (B ↔ C): 
     - HIGH → B-1, C+1
     - LOW → B+1, C-1
   - For V3 (C ↔ D): 
     - EQUAL → D+1
     - LOW → C+1, D-1
   - For V1 (A ↔ B): 
     - HIGH → A-1, B+1
3. Clamp any negative levels to 0

## Verification
Confirm that the applied changes match the specific rules from trajectory H01 for observed comparison states (HIGH/LOW/EQUAL) returned by the reused skill.

## Constraints / Guardrails
- Only applies confirmed patterns from trajectory H01 (unobserved cases remain untested)
- Negative tank levels are clamped to 0
- Changes apply to all four tanks simultaneously
- Does not assume behavior for unobserved comparison states (e.g., V2 EQUAL, V3 HIGH, V1 LOW)

## Output
Modified water levels [A', B', C', D'] after applying trajectory H01-specific valve effects based on tank comparisons
