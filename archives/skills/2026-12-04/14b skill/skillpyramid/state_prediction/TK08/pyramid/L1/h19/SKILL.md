---
name: state-prediction-tk08-h19
description: |
  Skill: Valve Action Effects Based on Comparison
---

# Valve Action Effects Based on Comparison

## Purpose
Apply specific water level changes to tanks based on valve comparisons using standardized logic

## When to Use
After determining valve comparison state via [reuse skill: valve-comparison-logic | when: valve action preparation | provides: tank comparison state] to execute rule-based effects

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened
- Comparison state (HIGH, LOW, EQUAL) from valve-comparison-logic

## Workflow
1. Use [reuse skill: valve-comparison-logic | when: valve action preparation | provides: tank comparison state] to determine the current state of the valve's connected tanks
2. Apply rule-based effects based on comparison state:
   - For V2 (B-C) when HIGH: 
     - B increases by 1, C decreases by 1
   - For V3 (C-D) when LOW: 
     - C decreases by 1, D increases by 1
   - For V1 (A-B) when LOW: 
     - B decreases by 1, D increases by 1
3. Handle unresolved cases with documented variations:
   - V3 LOW may show conflicting changes (C-1/D+1 vs. A-1/D+1)
   - V2 HIGH may involve additional changes (A-1 in untested scenarios)

## Verification
Confirm that:
- The comparison state is correctly obtained from valve-comparison-logic
- Rule-based effects match documented patterns (H19 steps 1-7)
- Unresolved cases are properly noted and tested

## Constraints / Guardrails
- Only applies to specific valve-tank pairs (V1: A-B, V2: B-C, V3: C-D)
- Requires explicit comparison state input from valve-comparison-logic
- Unresolved cases require additional validation before deployment

## Output
Updated water levels [A, B, C, D] after applying valve action effects
