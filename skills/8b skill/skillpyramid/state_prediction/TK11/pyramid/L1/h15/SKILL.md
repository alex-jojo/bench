---
name: state-prediction-tk11-h15
description: |
  Applies valve delta rules for HIGH comparison cases using standardized delta vectors
---

### Skill: Valve Delta Rules for HIGH Comparisons  
**Applicability:**  
- **Valve V1 (A-B):** When **B > A** (HIGH), apply delta from [reuse skill: valve-delta-rules | when: V1 HIGH | provides: delta vector].  
- **Valve V2 (B-C):** When **B > C** (HIGH), apply delta from [reuse skill: valve-delta-rules | when: V2 HIGH | provides: delta vector].  

**Evidence from Trajectory H15:**  
- **V1 HIGH:** Observed in step 2 (before `[7,10,6,8]` → after `[8,9,6,8]`), confirming `A+1, B-1, C/D 0`.  
- **V2 HIGH:** Observed in steps 1, 3–8 (e.g., before `[7,10,6,8]` → after `[7,10,6,7]`), confirming `D-1` for B > C.  

**Workflow**  
1. **Identify Valve and Comparison Case**:  
   - For V1 (A-B): Compare A and B to determine if B > A (HIGH).  
   - For V2 (B-C): Compare B and C to determine if B > C (HIGH).  
2. **Retrieve Delta Vector**:  
   - Use [reuse skill: valve-delta-rules | when: V1 HIGH | provides: delta vector] for V1 HIGH.  
   - Use [reuse skill: valve-delta-rules | when: V2 HIGH | provides: delta vector] for V2 HIGH.  
3. **Apply Delta Vector**:  
   - Update all four tanks simultaneously: `next_state[i] = max(0, before[i] + delta[i])`.  
4. **Clamp Negative Values**:  
   - Ensure no tank level falls below zero.  

**Verification**  
- Confirm delta vector matches valve and comparison case (V1/V2 HIGH).  
- Ensure all four tanks are updated with the delta.  
- Verify negative levels are clamped to zero.  

**Constraints / Guardrails**  
- Only the specified valve (V1 or V2) is active; others remain unchanged.  
- Deltas are fixed per valve/comparison case.  
- Clamping to zero is enforced for negative values.  

**Output**  
New water levels [A', B', C', D'] after applying the valve's delta vector for HIGH comparisons.
