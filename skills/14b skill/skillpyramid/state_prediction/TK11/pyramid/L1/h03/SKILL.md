---
name: state-prediction-tk11-h03
description: |
  Skill: Valve Action Patterns from Trajectory H03 with Delta Application Reuse
---

# Valve Action Patterns from Trajectory H03

## Purpose
Apply observed valve-specific delta rules for V1 and V2 based on tank comparison cases, delegating delta application to a shared reusable skill.

## When to Use
When executing valve actions from Trajectory H03 where V1 (A-B) or V2 (B-C) are opened, and their comparison cases (LOW, EQUAL) are known.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1 or V2)
- Predefined delta vector for the valve's comparison case (LOW, EQUAL)

## Workflow
1. Identify valve-comparison case for the opened valve:
   - V1: Compare A and B (LOW if A < B, EQUAL if A = B)
   - V2: Compare B and C (HIGH if B > C)
2. [reuse skill: valve-comparison-delta-application | when: valve action and comparison case determined | provides: delta application with clamping]
3. Apply the result of the reuse to update all four tanks

## Verification
- Confirm the reused delta vector matches the observed rules for:
  - V1 LOW: [A+1, B-1, C+0, D+1]
  - V1 EQUAL: [A-1, B+1, C+0, D+0]
  - V2 HIGH: [A+0, B+0, C+0, D-1]
- Ensure all tank levels are nonnegative after application

## Constraints / Guardrails
- Only supports observed cases from Trajectory H03 (V1 LOW/EQUAL, V2 HIGH)
- Unresolved cases (V1 HIGH, V2 LOW/EQUAL, V3) require additional data
- Relies on the shared skill for delta application mechanics

## Output
Updated water levels [A', B', C', D'] after applying trajectory-specific delta rules with zero clamping
