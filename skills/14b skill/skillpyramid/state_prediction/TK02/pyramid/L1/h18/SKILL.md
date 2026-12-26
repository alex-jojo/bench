---
name: state-prediction-tk02-h18
description: |
  Skill: Valve Action Effects from Trajectory H18 with Delta Application
---

# Valve Action Effects from Trajectory H18

## Purpose
Predict water levels after opening a single valve using predefined delta rules for tested comparison states, with core delta application delegated to a shared skill.

## When to Use
When applying valve effects from Trajectory H18 where tank comparisons (HIGH/EQUAL/LOW) for V1 (A-B), V2 (B-C), or V3 (C-D) are known, and predefined delta vectors exist for tested cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for tested cases:
  - **V1 (A-B):**  
    - HIGH: `[-1, 0, -1, +1]`  
    - EQUAL: `[+1, 0, 0, -1]`  
    - LOW: `[+1, 0, 0, 0]`  
  - **V2 (B-C):**  
    - HIGH: `[-1, 0, 0, 0]`  
  - **V3 (C-D):**  
    - LOW: `[-1, 0, -1, 0]`  

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Determine comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve and comparison case known | provides: delta vector application]
5. Return updated water levels [A', B', C', D']

## Verification
- Confirm comparison case matches valve's connected tanks
- Verify delta vector matches predefined rules for tested cases
- Note unresolved cases (V2 EQUAL/LOW, V3 HIGH/EQUAL) as untested

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta rules are predefined only for tested cases (others are unverified)

## Output
Updated water levels [A', B', C', D'] after applying tested delta rules
