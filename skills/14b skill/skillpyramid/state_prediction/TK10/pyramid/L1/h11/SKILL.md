---
name: state-prediction-tk10-h11
description: |
  Skill: Valve Action Rules from Trajectory H11
---

# Valve Action Rules from Trajectory H11

## Purpose
Apply trajectory-specific valve rules for tank level adjustments based on observed patterns in H11 data

## When to Use
When processing valve actions from the H11 trajectory with known comparison-based adjustment rules

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action requires tank comparison | provides: updated tank levels based on comparison state]
2. Apply trajectory-specific overrides for observed cases:
   - For V1 (A/B): Only apply B-1 when A < B (LOW)
   - For V2 (B/C): Only apply B-1 when B > C (HIGH)
   - For V3 (C/D): Apply D-1 when C < D (LOW), C-1 when C > D (HIGH)
3. Note: Unresolved cases (EQUAL states, unobserved comparison directions) remain undefined per H11 data

## Verification
- Confirm comparison state matches observed patterns from H11
- Verify adjustments align with trajectory-specific rules
- Ensure no tank levels fall below 0

## Constraints / Guardrails
- Only applies to H11 trajectory data
- Does not handle unobserved comparison states
- Non-assigned tank changes (e.g., D changing during V1) remain unexplained

## Output
Water levels [A, B, C, D] after applying H11-specific valve adjustment rules
