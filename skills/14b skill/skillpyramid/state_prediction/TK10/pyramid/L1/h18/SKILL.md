---
name: state-prediction-tk10-h18
description: |
  Skill: Valve Effect Rules from Observed Trajectory H18 with Shared Adjustment Logic
---

# Valve Effect Rules from Observed Trajectory H18

## Purpose
Apply valve-specific water level adjustments based on observed trajectory H18, leveraging a shared mechanism for tank comparison and level changes.

## When to Use
When simulating valve operations (V1, V2, or V3) on tank levels [A, B, C, D] using rules derived from trajectory H18, with support for known comparison states (HIGH/EQUAL/LOW).

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)
- Observed rules for tested comparison states (e.g., V1-A/B LOW, V2-B/C EQUAL, etc.)

## Workflow
1. Identify the valve being opened (V1, V2, or V3).
2. [reuse skill: tank-comparison-level-adjustment | when: valve action is specified | provides: updated tank levels based on comparison state]
3. Apply the predefined adjustments for the valve and comparison state observed in trajectory H18:
   - For V1-A/B: Use rules when A is LOW (A < B).
   - For V2-B/C: Use rules when B is EQUAL (B = C).
   - For V3-C/D: Use rules when C is HIGH (C > D) or EQUAL (C = D).
4. Clamp any negative tank levels to 0.

## Verification
- Confirm the valve-specific rules from H18 are applied only for tested comparison states.
- Ensure no tank level falls below 0 after adjustments.
- Validate that the shared skill's output aligns with the observed trajectory rules.

## Constraints / Guardrails
- Only apply rules for comparison states explicitly tested in H18 (e.g., avoid assuming V1 behavior when A ≥ B).
- Do not assume unobserved valve behaviors (e.g., V2 when B ≠ C).
- Clamp negative levels to 0 after adjustments.

## Output
The updated water levels of all four tanks [A, B, C, D] after applying the valve-specific adjustments for tested comparison states from trajectory H18.
