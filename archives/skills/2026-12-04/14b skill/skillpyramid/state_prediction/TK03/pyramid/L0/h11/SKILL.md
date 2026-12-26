---
name: state-prediction-tk03-h11
description: |
  Provisional Skill for Valve Operations
---

### Provisional Skill for Valve Operations

**Observed Rules (Supported by Trajectory H11):**  
1. **V2 (B=C → EQUAL):** Decrease A and C by 1.  
   - *Example:* Step 1: `[4,4,4,7]` → `[3,4,3,7]`.  

2. **V2 (B>C → HIGH):** Increase D by 1.  
   - *Example:* Step 2: `[3,4,3,7]` → `[3,4,3,8]`.  

3. **V3 (C<D → LOW):** Decrease A by 1, increase B and C by 1.  
   - *Example:* Step 3: `[3,4,3,8]` → `[2,5,4,8]`.  

4. **V1 (A<B → LOW):** Increase B by 1, decrease D by 1.  
   - *Example:* Step 4: `[2,5,4,8]` → `[2,6,4,7]`.  

**Unresolved Cases:**  
- No evidence for V2 (B < C → LOW), V1 (EQUAL/HIGH), or V3 (EQUAL/HIGH). These remain untested.  

**Applicability:**  
- The rules above apply to the observed comparison cases in H11. Other scenarios (e.g., V2 in LOW) require further testing.  

**Note:** A single trajectory cannot confirm universal rules; alternative explanations for untested cases are possible.
