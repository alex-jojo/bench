---
name: state-prediction-tk10-h02
description: |
  Skill: Valve Rule Inference from Trajectory Observations with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules**  
The trajectory provides evidence for specific delta vectors per valve and comparison case. Rules are derived from observed steps:  

- **Valve V1**:  
  - **EQUAL** (A == B): Δ = [0, +1, 0, 0]  
    *Example*: Step 1 (A=7, B=7 → B increases by 1).  
  - **LOW** (A < B): Δ = [0, -1, 0, +1]  
    *Example*: Step 2 (A=7, B=8 → B decreases by 1, D increases by 1).  

- **Valve V2**:  
  - **HIGH** (B > C): Δ = [+1, -1, 0, -1]  
    *Example*: Step 6 (B=9, C=5 → A increases by 1, B decreases by 1, D decreases by 1).  

- **Valve V3**:  
  - **LOW** (C < D): Δ = [0, 0, 0, -1]  
    *Example*: Step 4 (C=5, D=6 → D decreases by 1).  
  - **EQUAL** (C == D): Δ = [+1, +1, 0, -1]  
    *Example*: Step 5 (C=5, D=5 → A and B increase by 1, D decreases by 1).  

**Unresolved Cases**  
- **Valve V1**: No evidence for **HIGH** (A > B) comparison.  
- **Valve V2**: No evidence for **EQUAL** (B == C) or **LOW** (B < C) comparisons.  
- **Valve V3**: No evidence for **HIGH** (C > D) comparison.  

**Applicability**  
These rules apply only to the observed comparison cases in the trajectory. Other scenarios (e.g., V1 with HIGH, V2 with EQUAL) remain untested and could have different delta vectors.  

**Key Takeaway**  
The trajectory confirms specific delta patterns for certain valves and comparisons but does not rule out alternative rules for unobserved cases. Future tasks must validate these rules against new data.

## Workflow
1. Identify the specified valve and comparison case from the trajectory.  
2. [reuse skill: delta-vector-application | when: valve-comparison-case | provides: delta-apply]  
3. Use the returned state to infer subsequent valve actions.  

## Verification
- Confirm delta-vector-application is invoked with correct valve and comparison case.  
- Validate that tank levels are updated with the returned state.
