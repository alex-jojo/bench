---
name: state-prediction-tk02-h13
description: |
  Skill: Valve Action Rules from Trajectory H13 with Delta Application Delegation
---

# Valve Action Rules from Trajectory H13 with Delta Application Delegation

## Purpose
Apply valve-specific delta vectors to tank levels based on observed comparison cases from trajectory H13, delegating the core delta application logic to a shared skill.

## When to Use
When executing valve actions (V1, V2, or V3) in scenarios matching the tested comparison cases from trajectory H13 (e.g., V1 HIGH, V2 EQUAL, V3 LOW).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for tested comparison cases:
  - V1 HIGH: [-1, 0, -1, +1]
  - V1 EQUAL: [+1, 0, 0, -1]
  - V2 EQUAL: [0, 0, +1, 0]
  - V2 HIGH: [-1, 0, 0, 0]
  - V3 LOW: [0, 0, -1, 0]

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the predefined delta vector for the valve and comparison case
5. [reuse skill: valve-delta-application | when: valve action with predefined delta rules | provides: tank level updates based on comparison state]
6. For untested comparison cases (V1 LOW, V2 LOW, V3 EQUAL/HIGH), apply caution or request additional data

## Verification
- Confirm the comparison case matches trajectory H13's tested scenarios
- Verify the correct delta vector was retrieved from predefined rules
- Ensure negative levels are clamped to zero via the shared skill

## Constraints / Guardrails
- Only applicable to tested comparison cases in trajectory H13
- Unresolved cases require explicit handling or data collection
- Delta rules are fixed for this skill's context

## Output
Updated water levels [A', B', C', D'] after applying trajectory H13's tested delta rules
