---
name: state-prediction-tk04-h04
description: |
  Skill: Valve Action Outcomes Based on Tank Comparisons
---

# Valve Action Outcomes Based on Tank Comparisons

## Purpose
Determine water level changes after opening a valve by comparing connected tanks and applying observed patterns, while documenting inconsistencies in valve behavior.

## When to Use
When executing a valve action and needing to predict the resulting tank levels based on comparison states (HIGH/LOW/EQUAL).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action | provides: tank comparison and level changes]
2. Document observed inconsistencies:
   - V1's HIGH (A > B) behavior shows conflicting outcomes (e.g., Step 4 vs. Steps 3/8)
   - V2's LOW (B < C) case in Step 7 produced no change, indicating potential edge case or data anomaly
   - V3's EQUAL (C = D) rule consistently increases D by 1

## Verification
Confirm that:
- The shared skill's output matches known patterns for V2 (EQUAL/LOW) and V3 (HIGH/EQUAL)
- Inconsistencies in V1's HIGH behavior are explicitly noted and not assumed
- Edge cases (e.g., Step 7 V2) are flagged for further testing

## Constraints / Guardrails
- Only the specified valve is active during execution
- Negative levels are clamped to 0
- Inconsistent V1 patterns must be explicitly handled in higher-level logic
- Unresolved cases (e.g., Step 7 V2) require additional validation

## Output
Modified water levels [A', B', C', D'] with explicit notes on any unverified or inconsistent outcomes
