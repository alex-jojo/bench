---
name: state-prediction-tk10-h09
description: |
  Skill for Valve Actions Based on Trajectory H09 with Shared Adjustment Logic
---

# Skill for Valve Actions Based on Trajectory H09

## Purpose
Delegate valve-specific tank level adjustments to a shared comparison-and-adjustment mechanism while preserving trajectory-specific constraints and observed behaviors.

## When to Use
When executing valve actions on trajectory H09, relying on predefined tank comparison rules for V1, V2, and V3.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. Use the shared tank comparison adjustment skill to evaluate the valve's assigned tank pair and apply level changes based on the comparison state.
   ```text
   [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: updated tank levels based on comparison]
   ```
2. Apply trajectory H09-specific constraints to the shared skill's output:
   - V3 (C-D): Only apply changes when C is LOW compared to D (C < D)
   - V2 (B-C): Only apply changes when B is HIGH or EQUAL to C (B ≥ C)
   - V1 (A-B): Apply changes only when A is HIGH compared to B (A > B)
3. Clamp any negative tank levels to 0 after adjustments.

## Verification
- Confirm that the shared skill's output aligns with trajectory H09's observed rules:
  - V3: D decreases by 1 when C < D
  - V2: B decreases by 1 when B ≥ C
  - V1: A increases by 1 when A > B
- Ensure no changes occur for untested cases (e.g., V1 when B is LOW)

## Constraints / Guardrails
- Do not apply adjustments for unobserved comparison states (e.g., V1 when B is LOW)
- Only apply rules explicitly validated by trajectory H09's evidence
- Rely on shared skill for core comparison logic but restrict its application to trajectory-specific conditions

## Output
The updated water levels of all four tanks [A, B, C, D] after applying trajectory H09's valve-specific adjustments through the shared comparison-and-adjustment mechanism
