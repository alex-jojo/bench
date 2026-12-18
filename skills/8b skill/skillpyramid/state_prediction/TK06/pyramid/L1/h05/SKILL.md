---
name: state-prediction-tk06-h05
description: |
  Skill: Valve Rule Inference for V2 and V3 with Delta Vector Reuse
---

### Skill: Valve Rule Inference for V2 and V3 with Delta Vector Reuse

**Rules Derived from Trajectory H05:**

1. **Valve V2 (B ↔ C):**
   - **Comparison Case: LOW (B < C):**  
     Use delta `[+1, 0, -1, -1]` for all tanks.  
   - **Comparison Case: HIGH (B > C):**  
     Use delta `[0, 0, +1, -1]` for all tanks.  
   - **EQUAL:** Not tested in this trajectory.  

2. **Valve V3 (C ↔ D):**
   - **Comparison Case: HIGH (C > D):**  
     Use delta `[0, +1, -1, +1]` for all tanks.  
   - **Comparison Case: LOW (C < D):**  
     Use delta `[0, +1, 0, -1]` for all tanks.  
   - **EQUAL:** Not tested in this trajectory.  

**Key Observations:**  
- The rules are deterministic for observed comparison cases (LOW/HIGH).  
- EQUAL cases remain untested and could have alternative behaviors.  
- This skill delegates delta vector application to the shared atomic operation.  

**Applicability:**  
This skill applies to valves V2 and V3, using the shared delta vector application mechanism.  

## Purpose
Infer valve rules for V2 and V3 based on comparison cases, delegating delta vector application to a shared atomic operation.  

## When to Use
- When analyzing valve behavior for V2 or V3 with known comparison cases (LOW/HIGH).  
- After determining the comparison case via tank level comparisons.  

## Inputs / Expected Context
- `valve`: "V2" or "V3" (valve being analyzed).  
- `before`: [A, B, C, D] tank levels before valve action.  
- `comparison_case`: "LOW" or "HIGH" (EQUAL not tested).  

## Workflow
1. **Determine Comparison Case**:  
   - For V2: Compare B and C (B ↔ C).  
   - For V3: Compare C and D (C ↔ D).  
   - Use "HIGH" if left > right, "LOW" if left < right.  

2. **Fetch Delta Vector**:  
   - For V2:  
     - LOW → `[+1, 0, -1, -1]`  
     - HIGH → `[0, 0, +1, -1]`  
   - For V3:  
     - HIGH → `[0, +1, -1, +1]`  
     - LOW → `[0, +1, 0, -1]`  

3. **Apply Delta Vector**:  
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve and delta_vector | provides: tank level updates]
   ```  
   - Pass `valve`, `before`, and `delta_vector` to the shared skill.  
   - Clamp negative results to zero.  

## Verification
- Confirm delta vector matches specified rules for the valve and comparison case.  
- Validate that the shared skill applies the delta to all tanks simultaneously.  

## Constraints / Guardrails
- Requires the shared skill to define delta vectors for all valves and comparison cases.  
- Does not handle EQUAL comparisons (untested in this trajectory).  
- Assumes correct comparison case determination.  

## Output
- A list of four integers [A, B, C, D] representing updated tank levels after delta application.
