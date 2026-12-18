---
name: state-prediction-tk06-h06
description: |
  Skill: Valve Rule Inference from Trajectory H06 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H06

#### Supported Rules
- **V1 (A-B)**:
  - **EQUAL**: Δ = [0, -1, -1, 0]  
    *(A remains, B↓1, C↓1, D remains)*  
  - **HIGH**: Δ = [1, 0, -1, 1]  
    *(A↑1, B remains, C↓1, D↑1)*  
  - **LOW**: Untested  
- **V2 (B-C)**:
  - **HIGH**: Δ = [0, 0, +1, -1]  
    *(B remains, C↑1, D↓1)*  
  - **EQUAL**: Δ = [1, 0, 0, 0]  
    *(A↑1, B/C/D remain)*  
  - **LOW**: Untested  
- **V3 (C-D)**: Not observed in this trajectory.

#### Applicability
- Rules are derived from observed transitions in **H06**. For example:
  - V1's **EQUAL** rule is validated by the first step (A=3, B=3 → B↓1, C↓1).  
  - V2's **HIGH** rule is validated by the second step (B=2, C=1 → C↑1, D↓1).  
- **Unresolved cases**:
  - **LOW** comparisons for V1 and V2 are not tested in this trajectory.  
  - **V3** rules are entirely untested.  
  - The delta vectors for V1 and V2 affect **all four tanks**, contradicting their assigned connections (A-B and B-C), but this is required to match the observed after states.  

#### Evidence
- **H06** successfully reaches the goal with budget 5, confirming the rules' validity for tested cases.  
- **Untested possibilities** (e.g., V3 rules, LOW cases) remain open for future validation.  

#### Notes
- The delta vectors for V1 and V2 imply non-local effects, which may be a design quirk or a misinterpretation of the problem's valve mechanics.  
- The skill assumes the rules apply universally unless contradicted by new data.

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve (V1, V2, or V3) and calculate its comparison case (HIGH/EQUAL/LOW) based on connected tanks.
2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules (e.g., `[+1, 0, -1, +1]` for V1 HIGH).
3. **Apply Delta Vector**:  
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve opened | provides: tank level updates]  

## Inputs / Expected Context
- `valve`: The valve being opened (V1, V2, or V3).
- `before`: A list of four integers [A, B, C, D] representing the current tank levels.
- `comparison_case`: "HIGH", "EQUAL", or "LOW" based on the connected tanks' levels.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined based on the valve's connected tanks.
- Does not handle untested comparison cases (e.g., V2 EQUAL) as they may have undefined deltas.
