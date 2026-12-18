---
name: state-prediction-tk06-h01
description: |
  Skill: Valve Delta Rules for Comparison Cases with Delta Application Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

#### Supported Rules
1. **Valve V2 (B ↔ C)**  
   - **EQUAL (B = C)**: Delta = `[+1, 0, 0, 0]`  
     *Example: Trajectory H01, Step 1 (B=3, C=3 → A increases by 1).*  
   - **HIGH (B > C)**: Delta = `[0, 0, 0, 0]`  
     *Example: Trajectory H01, Step 4 (B=5, C=3 → no change).*  

2. **Valve V3 (C ↔ D)**  
   - **HIGH (C > D)**: Delta = `[0, +1, 0, +1]`  
     *Example: Trajectory H01, Step 2 (C=3, D=2 → B and D increase by 1).*  
   - **LOW (C < D)**: Delta = `[0, +1, 0, -1]`  
     *Example: Trajectory H01, Step 3 (C=2, D=3 → B increases by 1, D decreases by 1).*  

3. **Valve V1 (A ↔ B)**  
   - **HIGH (A > B)**: Delta = `[+1, 0, -1, +1]`  
     *Example: Trajectory H01, Step 5 (A=11, B=5 → A increases by 1, C decreases by 1, D increases by 1).*  

#### Unresolved Cases
- **Valve V2 (B ↔ C)**:  
  - **LOW (B < C)**: No data provided.  
- **Valve V3 (C ↔ D)**:  
  - **EQUAL (C = D)**: No data provided.  
- **Valve V1 (A ↔ B)**:  
  - **EQUAL (A = B)**, **LOW (A < B)**: No data provided.  

#### Observations
- **Consistency**: Rules for V2 (EQUAL), V3 (HIGH/LOW), and V1 (HIGH) are validated by the trajectory.  
- **Unreliable Patterns**: Delta for V2 (HIGH) and other cases remain untested.  
- **Edge Cases**: Tank levels are clamped to zero (e.g., Step 4, D=1 → D=1 after delta -1).  

#### Applicability
- Use the above rules for **EQUAL**, **HIGH**, and **LOW** cases where data exists.  
- For **untested cases**, assume rules may vary or require additional evidence.  

#### Citation
- Trajectory H01 confirms rules for V2 (EQUAL), V3 (HIGH/LOW), and V1 (HIGH). Other cases remain unresolved.

## Workflow
1. **Determine Comparison Case**: Compare the two tanks connected to the valve using [reuse skill: apply-delta-vector-based-on-comparison | when: valve comparison case determined | provides: delta vector application].
2. **Fetch Delta Vector**: Retrieve the delta vector for the specified valve and comparison case from the skill-specific rules.
3. **Apply Delta Vector**: Use [reuse skill: apply-delta-vector-based-on-comparison | when: delta vector fetched | provides: tank level updates] to calculate new levels.

## Verification
- Confirm the delta vector is applied to all four tanks via the referenced skill.
- Ensure no tank level drops below zero (clamped to zero).
- Validate that the delta matches the expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires external rules to define delta vectors for each valve and comparison case.
- Assumes the comparison case is correctly determined via the referenced skill.
- Does not handle untested comparison cases as they may have undefined deltas.
