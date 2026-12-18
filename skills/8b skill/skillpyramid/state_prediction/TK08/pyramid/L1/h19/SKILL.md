---
name: state-prediction-tk08-h19
description: |
  Infers valve rules from trajectory observations using shared delta vectors
---

### Skill: Valve Rule Inference from Trajectory Observations

#### Purpose
Infers valve operation rules by analyzing trajectory data, leveraging shared delta vectors for consistent application.

#### When to Use
- When observing tank level changes after valve operations in a trajectory
- When resolving conflicts between observed deltas and shared rules

#### Inputs / Expected Context
- Trajectory of water levels before and after valve actions
- Valve identifier (V1/V2/V3)
- Comparison case (LOW/EQUAL/HIGH) between connected tanks

#### Workflow
1. Identify the valve and comparison case from the trajectory
2. [reuse skill: valve-delta-vectors-for-comparison-cases | when: identified valve and comparison | provides: standardized delta vectors]
3. Apply the retrieved delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Validate against observed outcomes, resolving conflicts with shared rules

#### Verification
- Confirm deltas match shared skill's vectors for V1 LOW, V2 HIGH, V3 LOW
- Check for inconsistencies in V2 EQUAL and V3 EQUAL cases
- Ensure negative values are clamped to zero

#### Constraints / Guardrails
- Relies on shared skill for delta vectors; does not redefine them
- Cannot handle untested comparison cases (e.g., V2 EQUAL)
- Assumes trajectory data is accurate and complete

#### Output
- Updated water levels [A, B, C, D] with applied deltas
- Documentation of resolved conflicts and untested scenarios
