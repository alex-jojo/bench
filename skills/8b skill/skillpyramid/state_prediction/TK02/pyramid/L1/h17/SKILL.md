---
name: state-prediction-tk02-h17
description: |
  Skill: Valve Rule Inference from Trajectory H17 with reuse of delta vectors for LOW cases
---

## Skill: Valve Rule Inference from Trajectory H17

### Supported Rules
- **Valve V2 (B-C connection):**  
  [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1, +1, 0, +1]]  
  *Applies to all four tanks simultaneously.*  

- **Valve V3 (C-D connection):**  
  [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1, 0, -1, 0]]  
  *Applies to all four tanks simultaneously.*  

### Unresolved Cases
- **Valve V2 (B-C connection):**  
  - **Comparison Case HIGH (B > C):**  
    *No evidence from trajectory H17.*  
    *Possibility: Delta vector could involve different changes (e.g., B decreases, C increases).*
- **Valve V3 (C-D connection):**  
  - **Comparison Case HIGH (C > D):**  
    *No evidence from trajectory H17.*  
    *Possibility: Delta vector might involve C decreasing and D increasing.*

### Observations
- The trajectory H17 exhausts the budget (reward 0), but individual steps align with the inferred rules.  
- All changes are applied simultaneously to all four tanks, even if the valve connects only two.  
- The rules for V2 and V3 are validated for specific comparison cases but remain untested for others.

## Purpose  
Infer valve rule deltas for specific comparison cases using standardized LOW delta vectors from a shared skill.

## When to Use  
- When analyzing trajectory H17's valve rule patterns  
- When comparison cases match LOW conditions for V2 or V3  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Valve action (V1, V2, or V3)  
- Comparison case confirmed as LOW for the valve's connected tanks  

## Workflow  
1. **Identify valve action and comparison case**  
2. **For V2 LOW**: Reuse valve-low-delta-v1-v2-v3 for delta `[-1, +1, 0, +1]`  
3. **For V3 LOW**: Reuse valve-low-delta-v1-v2-v3 for delta `[-1, 0, -1, 0]`  
4. **Apply deltas simultaneously to all four tanks**  
5. **Clamp values to ≥0**  

## Verification  
- Confirm deltas match observed examples in trajectory data  
- Ensure all four tanks receive full delta vector simultaneously  

## Constraints / Guardrails  
- Only valid for LOW comparison cases  
- Deltas are fixed and do not vary with tank values  
- Non-connected tanks receive full delta vector  
- Unresolved HIGH cases require separate rule definitions  

## Output  
- Updated tank levels [A, B, C, D] after applying valve-specific LOW deltas  
- Evidence for resolved cases, unresolved cases with possibilities
