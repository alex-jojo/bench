---
name: state-prediction-tk05-h10
description: |
  Skill: Valve Delta Rules from Trajectory H10 with Reuse
---

### Skill: Valve Delta Rules from Trajectory H10

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **EQUAL (C = D):** Δ = [0, 0, 0, +1]  
     *(Example: [3,8,7,7] → [3,8,7,8])*  
   - **LOW (C < D):** Δ = [0, -1, +1, +1]  
     *(Example: [3,8,8,9] → [3,7,9,10])*  

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** Δ = [0, 0, +1, 0]  
     *(Example: [3,8,7,8] → [3,8,8,8])*  

**Unresolved Cases:**
- **Valve V3 (HIGH C > D):** No data provided.  
- **Valve V2 (LOW B < C):** No data provided.  
- **Valve V1 (A & B):** No data provided.  

**Key Observations:**
- Non-connected tanks (e.g., B in V3's LOW case) may be affected by valve actions, contradicting initial assumptions.  
- The delta vector for a valve depends on the comparison case and the valve's tank pair.  
- Trajectory H10 confirms that the reward (goal achieved) is possible within the budget, but other scenarios remain untested.  

[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case are known | provides: standardized delta vector logic]

## Purpose
Applies specific valve delta rules from trajectory H10 while reusing standardized comparison-case delta logic from a shared skill.

## When to Use
When analyzing tank level changes for valves V2 and V3 in trajectory H10, with known comparison cases between connected tanks.

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order
- Valve action (V2 or V3)
- Comparison result (HIGH, EQUAL, or LOW) between the valve's connected tanks

## Workflow
1. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., B vs C for V2).
2. **Select Delta Vector**: 
   - For **V2 (B-C)**:
     - HIGH (B > C): [0, 0, +1, 0]
   - For **V3 (C-D)**:
     - EQUAL (C = D): [0, 0, 0, +1]
     - LOW (C < D): [0, -1, +1, +1]
3. **Apply Delta**: Use the shared skill to calculate full delta vector, then update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Verification
- Confirm deltas match observed examples (e.g., V2 HIGH increases C by 1, V3 LOW reduces B by 1 and increases C/D by 1).
- Ensure levels are clamped to ≥0 after updates.

## Constraints / Guardrails
- **Unresolved Cases**: Rules for V2 LOW, V3 HIGH, and V1 actions are untested and may vary.
- **Shared Logic Dependency**: Relies on the standardized delta rule skill for V1 and other unresolved cases.
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.
- **Clamping**: Negative results are set to 0.

## Output
Updated water levels in [A, B, C, D] order after applying the valve's delta vector.
