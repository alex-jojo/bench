---
name: state-prediction-tk06-h04
description: |
  Skill: Valve Delta Rules from Trajectory H04 with shared delta application
---

### Skill: Valve Delta Rules from Trajectory H04

#### Supported Rules:
1. **Valve V3 (C & D):**
   - **Comparison: LOW (C < D)** → Δ = [0, +1, 0, -1]  
     *Example:* Step 1 (C=7 < D=10 → B↑1, D↓1).  

2. **Valve V2 (B & C):**
   - **Comparison: HIGH (B > C)** → Δ = [0, 0, +1, -1]  
     *Example:* Steps 3–7 (B=12 > C=7–11 → C↑1, D↓1).  
   - **Comparison: EQUAL (B = C)** → Δ = [+1, 0, 0, 0]  
     *Example:* Step 8 (B=12 = C=12 → A↑1, others unchanged).  

#### Unresolved Cases:
- **Valve V3:**  
  - **HIGH (C > D)** and **EQUAL (C = D)** → No data to infer deltas.  
- **Valve V2:**  
  - **LOW (B < C)** → No data to infer deltas.  

#### Observations:
- The delta vectors for V2 and V3 are applied to **all four tanks**, not just the connected ones.  
- **Untested possibilities** include how valves behave in other comparison cases (e.g., V3 HIGH or V2 LOW).  

#### Evidence:
- Trajectory H04 successfully achieves the goal using the derived rules, validating their correctness for the observed cases.  

#### Limitations:
- The rules are **only applicable to the cases explicitly covered** in the trajectory.  
- Other scenarios (e.g., V3 HIGH or V2 LOW) remain **untested** and could have different deltas.  

## Purpose
Apply specific delta rules for valves V2 and V3 in observed comparison cases using a shared delta application mechanism.

## When to Use
- When applying delta rules for V2 (B & C) or V3 (C & D) in LOW/HIGH/EQUAL cases based on trajectory H04's observed patterns.

## Inputs / Expected Context
- `valve`: V2 or V3 (V1 not supported in this skill)
- `before`: [A, B, C, D] tank levels
- `comparison_case`: "LOW", "HIGH", or "EQUAL" (V1 not supported)

## Workflow
1. [reuse skill: apply-delta-vector-based-on-comparison | when: valve comparison case is determined | provides: standardized delta vector application]
2. For **Valve V3 (C & D)**:
   - If comparison_case == "LOW": trigger delta vector [0, +1, 0, -1]
3. For **Valve V2 (B & C)**:
   - If comparison_case == "HIGH": trigger delta vector [0, 0, +1, -1]
   - If comparison_case == "EQUAL": trigger delta vector [+1, 0, 0, 0]

## Verification
- Confirm delta vectors match observed examples (e.g., V3 LOW → B↑1, D↓1)
- Ensure no tank level drops below zero (clamped to zero)

## Constraints / Guardrails
- Only supports V2 and V3 with specific comparison cases
- Assumes correct comparison_case determination
- Does not handle untested comparison cases

## Output
- Updated [A, B, C, D] levels after applying delta vectors
