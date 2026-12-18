---
name: state-prediction-tk03-h07
description: |
  Skill: Valve Delta Rules and Applicability with Reuse
---

### Skill: Valve Delta Rules and Applicability

**Supported Rules:**  
- **V1 (A & B):**  
  - **HIGH (A > B):** `[+1, 0, 0, 0]`  
    *Example: Step 1 (A=9, B=8 → A+1, B=8).*  
  - **EQUAL (A = B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*  
  - **LOW (A < B):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*  

- **V2 (B & C):**  
  - **EQUAL (B = C):** `[-1, 0, -1, 0]`  
    *Example: Step 2 (B=8, C=8 → B-1, C-1).*  
  - **HIGH (B > C):** `[0, 0, +1, 0]`  
    *Example: Step 3 (B=8, C=7 → C+1).*  
  - **LOW (B < C):** `[0, 0, -1, 0]`  
    *Unobserved but inferred to balance B and C.*  

- **V3 (C & D):**  
  - **HIGH (C > D):** `[0, 0, -1, 0]`  
    *Example: Step 4 (C=7, D=3 → C-1).*  
  - **EQUAL (C = D):** `[0, 0, 0, 0]`  
    *Unobserved but inferred as no change.*  
  - **LOW (C < D):** `[0, 0, +1, 0]`  
    *Unobserved but inferred to balance C and D.*  

**Observations:**  
- **Step 6** (V2, B=8, C=6 → D+1) contradicts the inferred rule for V2's HIGH case. This may indicate an untested scenario or a rule exception. The evidence does not rule out this possibility, as the delta vector `[0, 0, 0, +1]` could imply an additional effect not tied to B/C, though this is inconsistent with the valve's defined connections.  

**Unresolved Cases:**  
- **V2's LOW case** (B < C) and **V3's LOW case** (C < D) remain untested. The rules for these cases are inferred but not validated by the given trajectory.  

**Applicability:**  
- The rules are applicable for the observed comparison cases in the trajectory. For unobserved cases (e.g., V2 LOW, V3 LOW), the rules are speculative and require further validation.  

### Workflow  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Retrieve Delta Vector**:  
   [reuse skill: valve-delta-vector-application | when: valve and comparison case identified | provides: delta vector for all tanks]  
4. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `new_level[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.  

### Verification  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

### Constraints / Guardrails  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

### Output  
New tank levels [A, B, C, D] after applying the valve's delta vector.
