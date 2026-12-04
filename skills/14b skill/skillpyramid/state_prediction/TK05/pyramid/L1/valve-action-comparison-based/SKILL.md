---
name: valve-action-comparison-based
description: |
  Abstract Skill: Determine valve action effects based on pairwise tank comparisons (HIGH, EQUAL, LOW)
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Provide a procedural framework for determining how opening a valve affects water levels by evaluating the comparison state between its assigned tanks.

## When to Use
When a valve is opened and the water levels of its assigned tanks need to be adjusted based on their relative comparison (HIGH, EQUAL, LOW).

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)
- Comparison state between the assigned tanks (HIGH, EQUAL, or LOW)

## Workflow
1. Identify the valve being opened and its assigned tanks.
2. Compare the left and right tanks of the valve:
   - If left > right → HIGH
   - If left == right → EQUAL
   - If left < right → LOW
3. Apply the valve-specific changes dictated by the observed comparison state (rules vary per valve and trajectory):
   - [reuse skill: state-prediction-tk05-h01 | when: V1 HIGH | provides: A-1, B+1]
   - [reuse skill: state-prediction-tk05-h02 | when: V3 HIGH | provides: B-1, D-1]
   - [reuse skill: state-prediction-tk05-h03 | when: V1 LOW | provides: A-1, C+1]
   - [reuse skill: state-prediction-tk05-h04 | when: V2 EQUAL | provides: A-1, C+1, D-1]
   - [reuse skill: state-prediction-tk05-h05 | when: V1 HIGH | provides: A-1, B+1, D+1]
   - [reuse skill: state-prediction-tk05-h06 | when: V2 LOW | provides: A+1, C+1]
   - [reuse skill: state-prediction-tk05-h07 | when: V3 LOW | provides: C+1, D+1]
   - [reuse skill: state-prediction-tk05-h08 | when: V3 HIGH | provides: B-1, D-1]
   - [reuse skill: state-prediction-tk05-h09 | when: V1 LOW | provides: A-1, C+1, B-1, D-1]
   - [reuse skill: state-prediction-tk05-h10 | when: V2 HIGH | provides: C+1]
   - [reuse skill: state-prediction-tk05-h11 | when: V2 EQUAL | provides: A-1, C+1, D-1]
   - [reuse skill: state-prediction-tk05-h12 | when: V3 LOW | provides: B+1, C+1, D+1]
   - [reuse skill: state-prediction-tk05-h13 | when: V3 HIGH | provides: B-1, D-1]
   - [reuse skill: state-prediction-tk05-h14 | when: V1 LOW | provides: A-1, C+1]
   - [reuse skill: state-prediction-tk05-h15 | when: V3 LOW | provides: B-1, C+1, D+1]
   - [reuse skill: state-prediction-tk05-h16 | when: V1 HIGH | provides: A-1, B+1]
   - [reuse skill: state-prediction-tk05-h17 | when: V2 LOW | provides: A+1, C+1]
   - [reuse skill: state-prediction-tk05-h18 | when: V1 HIGH | provides: A-1, B+1]
   - [reuse skill: state-prediction-tk05-h19 | when: V3 LOW | provides: C+1, D+1]
   - [reuse skill: state-prediction-tk05-h20 | when: V3 EQUAL | provides: D+1]
4. Ensure all changes occur simultaneously and clamp levels to zero if negative.

## Verification
Confirm that the changes align with the specific rules defined in the lower-level skills for the given valve and comparison state.

## Constraints / Guardrails
- This skill does not enforce specific rules for each valve-comparison combination.
- Lower-level skills must be consulted for exact changes based on trajectory-specific data.
- Changes to non-connected tanks (e.g., B during V3) are inferred from trajectory data and may vary.

## Output
A generalized procedure for determining valve action effects based on tank comparisons, delegating specific implementation to lower-level skills.
