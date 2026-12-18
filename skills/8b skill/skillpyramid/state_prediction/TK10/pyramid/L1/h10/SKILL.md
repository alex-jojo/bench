---
name: state-prediction-tk10-h10
description: |
  Skill: Valve Delta Rules from Trajectory H10 with Delta Vector Reuse
---

### Skill: Valve Delta Rules from Trajectory H10  
**Supported Rules:**  
- **V3 (C-D)**:  
  - **EQUAL (C = D)**: Δ = [**+1**, **+1**, **0**, **-1**] (observed in step 1).  
  - **HIGH (C > D)**: Δ = [**0**, **+1**, **-1**, **0**] (observed in step 3).  
- **V2 (B-C)**:  
  - **HIGH (B > C)**: Δ = [**+1**, **-1**, **0**, **-1**] (observed in step 2).  
- **V1 (A-B)**:  
  - **HIGH (A < B)**: Δ = [**0**, **-1**, **0**, **+1**] (observed in step 4).  

**Unresolved Cases:**  
- **V3 (LOW C < D)**, **V2 (EQUAL/LOW B-C)**, and **V1 (EQUAL/LOW A-B)**: No evidence in trajectory H10.  
- **V2 (LOW B < C)** and **V1 (LOW A < B)**: Not tested.  

**Observations:**  
- The trajectory successfully reaches the goal [5,8,3,3] within the budget, confirming the validity of the observed delta vectors.  
- All changes apply simultaneously to all four tanks, even if the valve only connects two.  

**Note:** This skill applies only to the observed cases. Untested scenarios (e.g., V3 with LOW) could have different deltas, but the evidence does not rule them out.

# Delta Vector Application for Valve-Comparison Cases

## Purpose
Applies a predefined delta vector to all four tanks (A, B, C, D) in parallel when a valve is opened, based on the comparison of its connected tanks. Levels are clamped to zero if negative.

## When to Use
- After determining the valve and comparison case (HIGH/EQUAL/LOW)
- When applying the delta vector from a valve-specific rule

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. Determine the valve and comparison case from the before state.
2. [reuse skill: delta-vector-application | when: valve and comparison case determined | provides: parallel delta application]
3. Use the specified delta vector for the valve-comparison pair.

## Verification
- Confirm the delta-vector-application skill updates all four tanks simultaneously.
- Verify levels are clamped to zero if negative.

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.
- Applies to all four tanks regardless of valve connections.
- No partial updates; all deltas are applied at once.

## Output
- New state [A', B', C', D'] with updated levels after delta application
