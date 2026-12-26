---
name: state-prediction-tk11-h20
description: |
  Skill: Valve Action Rules from Trajectory H20 (with delta application delegated)
---

# Valve Action Rules from Trajectory H20

## Purpose
Define valve-specific delta vectors for water level changes based on observed trajectory patterns, delegating the core delta application logic to a shared reusable skill.

## When to Use
When simulating water level changes for trajectory H20 under valve actions V1, V2, or V3 with known comparison cases (HIGH/LOW/EQUAL).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vector for the valve-case combination (HIGH/LOW/EQUAL) from H20's rules

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-case combination known | provides: delta application with clamping]
4. Document observed delta patterns specific to trajectory H20

## Verification
- Confirm delta vectors match H20's documented rules for each valve-case
- Validate output levels against trajectory observations (steps 3-8)
- Ensure reuse reference parameters align with shared skill requirements

## Constraints / Guardrails
- Only applies to trajectory H20's observed delta patterns
- Unobserved cases (V2 HIGH, V3 EQUAL/HIGH) remain undefined
- Requires explicit delta vectors as inputs for the shared skill

## Output
Water levels [A', B', C', D'] after applying H20-specific delta vectors with clamping
