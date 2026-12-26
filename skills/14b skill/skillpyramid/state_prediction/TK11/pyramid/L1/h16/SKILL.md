---
name: state-prediction-tk11-h16
description: |
  Skill: Valve Action Effects from Trajectory H16
---

# Valve Action Effects from Trajectory H16

## Purpose
Apply trajectory-specific delta rules for V2 (B < C) and V3 (C > D) from H16, delegating delta vector application to shared mechanism

## When to Use
When simulating valve actions from trajectory H16:
- V2 (B < C) with [0, -1, 0, +1] delta
- V3 (C > D) with [0, -1, -1, 0] delta

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Valve action (V2 or V3)
- Comparison case (LOW for V2, HIGH for V3)
- [reuse skill: valve-comparison-delta-application | when: valve action + comparison case | provides: delta application with clamping]

## Workflow
1. Identify valve-comparison case from current levels:
   - V2: Compare B vs C (LOW when B < C)
   - V3: Compare C vs D (HIGH when C > D)
2. [reuse skill: valve-comparison-delta-application | when: valve action + comparison case | provides: delta application with clamping]
3. Confirm output levels match H16 trajectory rules

## Verification
- Validate V2 applies [0, -1, 0, +1] when B < C
- Validate V3 applies [0, -1, -1, 0] when C > D
- Confirm clamping behavior through shared skill
- Ensure alignment with H16 trajectory examples

## Constraints / Guardrails
- Only applies to observed cases from H16 trajectory
- Does not handle unobserved cases (V1, EQUAL, or other comparison states)
- Relies on shared skill for delta application mechanics

## Output
Updated water levels [A', B', C', D'] after applying H16-specific deltas with clamping
